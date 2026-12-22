"""Final twenty Skill contracts, source digest isolation and repository completeness."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

import yaml
from scripts import capsule_loader

ROOT=Path(__file__).resolve().parents[1]
IDS=(
    "sim-bimanual-handover","sim-braced-drawer","sim-grasp-geometric","sim-make-room",
    "sim-pick-with-lift","sim-place-held-in-region","sim-push-object","sim-release-retreat",
    "sim-slide-to-table-edge","tower-carry-held-object","tower-continuous-ik-choice",
    "tower-entry-classification","tower-feedback-target","tower-pick-place-block",
    "tower-place-board-bimanual","tower-release-stability","tower-runtime-support-release",
    "tower-structure-strategy","tower-support-contact","tower-withdraw-after-release",
)
PURE={"tower-entry-classification","tower-feedback-target","tower-release-stability","tower-support-contact"}
LOADER_CHECK="""
import sys
import types
from pathlib import Path
from unittest.mock import patch
import yaml
import skill
import example

roots={p.stem for p in skill.PACKAGE_ROOT.iterdir() if p.suffix=='.py' or p.is_dir()}
roots.add('table_1000')
sys.modules['table_1000']=types.ModuleType('table_1000')
def local():
    return {k:v for k,v in sys.modules.items() if k.partition('.')[0] in roots
            or (k.startswith('_capsule_') and k!='_capsule_shared_loader')}
before=local()
path=sys.path[:]
bytecode=sys.dont_write_bytecode
example.main()
if local()!=before or sys.path!=path or sys.dont_write_bytecode!=bytecode:
    raise RuntimeError('Archived module scope leaked')
manifest=yaml.safe_load(Path('skill.yaml').read_text())
manifest['source']['public_sha256']='0'*64
with patch.object(yaml,'safe_load',return_value=manifest):
    try:
        skill.call()
    except ValueError as exc:
        if 'Public source digest mismatch' not in str(exc):raise
    else:raise RuntimeError('Wrong digest accepted')
if local()!=before or sys.path!=path or sys.dont_write_bytecode!=bytecode:
    raise RuntimeError('Digest refusal leaked import scope')
"""


class Batch4OfflineTests(unittest.TestCase):
    def package(self,name):
        return ROOT/"skills/sim"/name/"0.1.0"

    def run_example(self,package,args):
        proc=subprocess.run([sys.executable,"-B",*args],cwd=package,
                            env={**os.environ,"PYTHONDONTWRITEBYTECODE":"1"},
                            capture_output=True,text=True,timeout=90)
        self.assertEqual(proc.returncode,0,proc.stdout+proc.stderr)
        return json.loads(proc.stdout)

    def test_examples_both_modes(self):
        for name in IDS:
            with self.subTest(skill=name):
                package=self.package(name)
                evidence=json.loads((package/"evidence/validation.json").read_text())
                normal=self.run_example(package,["example.py"])
                optimized=self.run_example(package,["-O","example.py"])
                self.assertIs(normal["passed"],True)
                self.assertEqual(normal,optimized)
                self.assertEqual(normal,evidence["observed_output"])
                self.assertEqual(optimized,evidence["optimized_observed_output"])

    def test_source_and_scope(self):
        for name in IDS:
            with self.subTest(skill=name):
                package=self.package(name)
                manifest=yaml.safe_load((package/"skill.yaml").read_text())
                evidence=json.loads((package/"evidence/validation.json").read_text())
                source=manifest["source"]
                archive=ROOT/source["archive_path"]
                self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(),source["public_sha256"])
                self.assertEqual(source,evidence["source"])
                with self.assertRaisesRegex(ValueError,"Public source digest mismatch"):
                    capsule_loader.verified_source(archive,"0"*64)
                pure=name in PURE
                self.assertEqual(manifest["status"],"partial" if pure else "experimental")
                self.assertEqual(manifest["execution_status"],"offline-verified" if pure else "adapter-required")
                self.assertIs(manifest["runtime_verified"],pure)
                self.assertEqual(evidence["scope"],"offline-synthetic-example" if pure else "offline-mock-contract")
                self.assertIs(evidence["original_simulation_verified"],False)
                self.assertIs(evidence["hardware_verified"],False)
                self.assertTrue(manifest["coverage"]["untested"])

    def test_adapter_digest_and_isolation(self):
        for name in IDS:
            with self.subTest(skill=name):
                self.assertIs(self.run_example(self.package(name),["-O","-c",LOADER_CHECK])["passed"],True)

    def test_all_version_contracts_complete(self):
        packages=list((ROOT/"skills").glob("*/*/*/skill.yaml"))
        self.assertTrue(packages)
        for manifest_path in packages:
            with self.subTest(package=str(manifest_path.parent.relative_to(ROOT))):
                manifest=yaml.safe_load(manifest_path.read_text())
                for field in ("coverage","strengths","limitations"):
                    self.assertTrue(manifest.get(field),field)
                self.assertIn("verified",manifest["coverage"])
                self.assertTrue(manifest["coverage"]["untested"])
                # An experimental version can honestly have no verified coverage.
                if manifest["status"] in ("partial","verified"):
                    self.assertTrue(manifest["coverage"]["verified"])
                self.assertTrue((manifest_path.parent/"example.py").is_file())


if __name__=="__main__":
    unittest.main()
