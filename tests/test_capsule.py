"""Offline positive and negative regression checks. No vendor connection."""
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import numpy  # Load once before temporarily stubbing the vendor runtime.
import shutil
import subprocess
import sys
import tempfile
import threading
import types
import unittest
from unittest.mock import Mock, patch
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from scripts import capsule_loader, verify, verify_capsule

ROOT=Path(__file__).resolve().parents[1]
TEMP_ROOT=os.environ.get('CAPSULE_TEST_DIR')


def load(path, name):
    spec=importlib.util.spec_from_file_location(name, path)
    module=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class ContractTests(unittest.TestCase):
    def setUp(self):
        self.temp=tempfile.TemporaryDirectory(dir=TEMP_ROOT)
        self.root=Path(self.temp.name)
        self.rel=Path('skills/shared/pixel-error/1.0.0')
        self.package=self.root/self.rel
        shutil.copytree(ROOT/self.rel, self.package)
        self.manifest=self.package/'skill.yaml'

    def tearDown(self):
        self.temp.cleanup()

    def mutate(self, action):
        import yaml
        data=yaml.safe_load(self.manifest.read_text())
        action(data)
        self.manifest.write_text(json.dumps(data))

    def test_missing_entrypoint(self):
        self.mutate(lambda doc: doc.pop('entrypoint'))
        with self.assertRaisesRegex(ValueError, 'missing fields'):
            verify_capsule.validate_manifest(self.root,self.manifest)

    def test_empty_evidence(self):
        self.mutate(lambda doc: doc.update(evidence=[]))
        with self.assertRaisesRegex(ValueError,'nonempty'):
            verify_capsule.validate_manifest(self.root,self.manifest)

    def test_dangling_dependency(self):
        self.mutate(lambda doc: doc.update(skill_dependencies=['shared/nonexistent@1.0.0']))
        key,doc=verify_capsule.validate_manifest(self.root,self.manifest)
        self.assertTrue(verify_capsule.validate_dependencies({key:doc}))

    def test_tampered_pixel_value(self):
        code=self.package/'skill.py'
        code.write_text(code.read_text().replace('error_u = target_x - gripper_x','error_u = 0.0'))
        with patch.object(verify,'ROOT',self.root):
            self.assertFalse(verify.check_offline())

    def test_pixel_input(self):
        mod=load(self.package/'skill.py','pixel_test')
        for bad in (float('nan'),float('inf'),-float('inf')):
            with self.assertRaises(ValueError):
                mod.run([bad,0],[0,0])
            with self.assertRaises(ValueError):
                mod.run([0,0],[0,0],[bad,10])
        with self.assertRaises(ValueError):
            mod.run([0,0],[0,0],[0,10])
        self.assertEqual(mod.run([2,3],[1,1])['error_u_px'],1)


class ReplayTests(unittest.TestCase):
    def test_optimized_tampered_endpoint(self):
        source=ROOT/'scenes/sim/ex001-tower-65/1.0.0/replay'
        player=ROOT/'skills/sim/ex001-tower-real2sim-replay/0.1.0/player.py'
        with tempfile.TemporaryDirectory(dir=TEMP_ROOT) as folder:
            dest=Path(folder)
            for filename in ['scene.xml',*[f'track{i}.{ext}' for i in (1,2,3) for ext in ('json','npz')]]:
                shutil.copy2(source/filename,dest/filename)
            file=dest/'track1.json'; data=json.loads(file.read_text())
            data['events'][0]['measure']['q'][0]+=1.0
            file.write_text(json.dumps(data))
            for flags in ([],['-O']):
                completed=subprocess.run([sys.executable,'-B',*flags,str(player),'--verify'],
                           env={**os.environ,'CAPSULE_REPLAY_DIR':folder},capture_output=True,text=True)
                self.assertNotEqual(completed.returncode,0)
                self.assertIn('endpoint mismatch',completed.stderr)


class LoaderTests(unittest.TestCase):
    def test_pinned_source_and_restore(self):
        with tempfile.TemporaryDirectory(dir=TEMP_ROOT) as folder:
            root=Path(folder); source=root/'adapter.py'; sibling=root/'helper.py'
            sibling.write_text('value = 42\n')
            source.write_text('from helper import value\ndef run(): return value\n')
            digest=hashlib.sha256(source.read_bytes()).hexdigest()
            old=types.ModuleType('helper');old.value=-1
            oldpath=sys.path[:]
            with patch.dict(sys.modules,{'helper':old}):
                call=capsule_loader.pinned_entrypoint(source,root,'adapter','run',digest)
                self.assertEqual(call(),42)
                self.assertIs(sys.modules['helper'],old)
                self.assertEqual(sys.path,oldpath)
                self.assertNotIn('adapter',sys.modules)
                source.write_text('def run(): return 0\n')
                with self.assertRaisesRegex(ValueError,'digest'):
                    call()


    def test_real_pure_wrist_adapter(self):
        p=ROOT/'skills/shared/wrist-servo-reading-fusion/0.1.0/skill.py'
        wrapper=load(p,'test_wrist')
        oldpath=sys.path[:]
        reading,error=wrapper.call('right',[2.,3.],2.5,1.,{'center_px':2.,'gap_px':8.},
                                  {'edge_spread_mm':6.,'disagree_mm':3.})
        self.assertIsNone(error)
        self.assertEqual(reading.dx_mm,2.5)
        self.assertEqual(sys.path,oldpath)


class SDKTests(unittest.TestCase):
    def test_authentication_and_loopback(self):
        for version in ('0.1.0','0.2.0'):
            with self.subTest(version=version):
                stub=types.ModuleType('sdk65_runtime')
                stub.Fault=RuntimeError;stub.NAME=re.compile('.*');stub.ROOT=ROOT
                stub.SERIAL='test_serial';stub.ensure=Mock()
                stub.exclusive_start=Mock(side_effect=AssertionError('vendor connection attempted'));stub.locked=Mock()
                with patch.dict(sys.modules,{'sdk65_runtime':stub}):
                    mod=load(ROOT/f'skills/real/ex00165-vendor-sdk-service/{version}/skill.py','sdk_test')
                robot=Mock();robot.status.return_value={'ok':True};robot.execute.return_value={'ok':True};robot.observe.return_value={'ok':True}
                bearer='test_'+'a'*40
                with self.assertRaises(ValueError):
                    mod.make_server(robot,'0.0.0.0',0,bearer)
                with self.assertRaises(ValueError):
                    mod.serve('0.0.0.0',0)
                with patch.dict(os.environ, {'CAPSULE_SDK_HTTP_TOKEN': ''}):
                    with self.assertRaises(ValueError):
                        mod.serve('127.0.0.1',0)
                self.assertEqual(mod.loopback_host('::1'),'::1')
                server=mod.make_server(robot,'localhost',0,bearer)
                thread=threading.Thread(target=server.serve_forever,daemon=True);thread.start()
                url=f'http://127.0.0.1:{server.server_port}'
                try:
                    for endpoint, method in (('/status','GET'),('/execute','POST'),('/observe','POST')):
                        for header in ({},{'Authorization':'Bearer incorrect'}):
                            request=Request(url+endpoint,data=b'{}' if method=='POST' else None,headers=header,method=method)
                            with self.assertRaises(HTTPError) as error:
                                urlopen(request,timeout=3)
                            self.assertEqual(error.exception.code,401)
                    robot.status.assert_not_called();robot.execute.assert_not_called();robot.observe.assert_not_called()
                    headers={'Authorization':'Bearer '+bearer}
                    with urlopen(Request(url+'/status',headers=headers),timeout=3) as response:
                        self.assertEqual(response.status,200)
                    with urlopen(Request(url+'/execute',data=b'{}',headers=headers),timeout=3) as response:
                        self.assertEqual(response.status,200)
                    with urlopen(Request(url+'/observe',data=b'{}',headers=headers),timeout=3) as response:
                        self.assertEqual(response.status,200)
                    robot.observe.assert_called_once_with(views=None,include_images=False)
                    robot.execute.assert_called_once_with({})
                    stub.exclusive_start.assert_not_called()
                finally:
                    server.shutdown();server.server_close();thread.join()


if __name__=='__main__':
    unittest.main()
