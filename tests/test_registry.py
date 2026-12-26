"""Offline checks for discoverability, version selection, and invalid references."""
import copy
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest

from scripts import asset_registry, verify_capsule

ROOT = Path(__file__).resolve().parents[1]


class RegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = json.loads((ROOT / 'library/catalog.json').read_text(encoding='utf8'))

    def query(self, *args):
        output = subprocess.check_output([sys.executable, '-X', 'utf8', '-B', 'capsule.py', *args], cwd=ROOT)
        return json.loads(output)

    def test_search_and_inspect(self):
        results = self.query('search', '抓住', '--env', 'sim')['results']
        self.assertIn('sim/sim-grasp-geometric@0.1.0', [s['ref'] for s in results])
        selected = self.query('search', '粉杯', '--embodiment', 'ex001-dual-g')['results'][0]
        record = self.query('inspect', selected['ref'])
        self.assertEqual(record['observations'][0]['result'], 'stopped')
        self.assertEqual(record['execution_status'], 'adapter-required')
        self.assertEqual(self.query('inspect','real/ex00165-vendor-sdk-service@0.1.0')['version'],'0.1.0')
        self.assertIn('real/ex001-tabletop@0.1.0',self.query('doctor','real/ex001-tabletop')['versions'])

    def test_tree_and_cycle(self):
        tree = self.query('tree', 'shared/ex001-pink-cup-transfer')
        self.assertEqual(tree['dependencies'][0]['ref'], 'shared/ex001-transfer@0.1.0')
        self.assertTrue(verify_capsule.validate_dependencies({
            'a': {'skill_dependencies':['b']}, 'b': {'skill_dependencies':['a']}}))

    def test_alias_collision(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / 'capabilities/test.yaml'
            path.parent.mkdir()
            data = copy.deepcopy(self.catalog['domains'][0])
            data['id'] = 'test'
            data['actions'][1]['aliases'].append(data['actions'][0]['zh'])
            path.write_text(json.dumps(data), encoding='utf8')
            with self.assertRaisesRegex(ValueError, 'Ambiguous'):
                asset_registry.capability_index(root, [], {data['source_category']})

    def test_separate_default_pin(self):
        with TemporaryDirectory() as folder:
            root = Path(folder)
            path = root / 'registry/recommendations/sim/foo.yaml'
            path.parent.mkdir(parents=True)
            versions = {('sim','foo'): [(Path('1.0.0/skill.yaml'), {'recommended':True}),
                                        (Path('1.1.0/skill.yaml'), {})]}
            for choice in ['1.1.0','1.0.0','1.2.0']:
                path.write_text(json.dumps(dict(skill='sim/foo',version=choice,reason='fixture')), encoding='utf8')
                if choice == '1.2.0':
                    with self.assertRaises(ValueError):
                        asset_registry.recommendations(root, versions)
                else:
                    self.assertEqual(asset_registry.recommendations(root, versions)['sim','foo']['version'], choice)

    def test_all_registered_skills_discoverable(self):
        keys = {s['environment']+'/'+s['id'] for s in self.catalog['skills']}
        discovered = {skill for d in self.catalog['domains'] for a in d['actions'] for skill in a['skills']}
        self.assertEqual(keys, discovered)
        for lang, filename in [('zh','capabilities.md'),('en','capabilities.en.md')]:
            page = (ROOT / 'library' / filename).read_text(encoding='utf8')
            for skill in self.catalog['skills']:
                self.assertIn(skill['spec_' + lang], page)
