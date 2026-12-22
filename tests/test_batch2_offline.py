"""Batch 2: pure examples and host-dependent offline contract exercises."""
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import unittest

import yaml

from scripts import capsule_loader

ROOT = Path(__file__).resolve().parents[1]
REAL = (
    "ex001-post-home-controller-check",
    "ex00165-gripper-feedback",
    "ex00165-motion-guard",
    "ex00165-observation-clock-check",
    "ex00165-readback-observe",
    "ex00165-sdk-read",
    "ex00165-sdk-release",
    "ex00165-sdk-result",
    "ex00165-sdk-rgbd",
    "ex00165-sdk-run-reviewed",
    "ex00165-sdk-session",
    "ex00165-sdk-status",
    "ex00185-home-check",
    "ex00185-reviewed-approach",
    "ex00185-wrist-observation",
    "ex00185-pen-label-error",
)
SIM = ("liquid-observed-pour-sequence", "particle-pour-region-classification")
PURE = {
    "ex001-post-home-controller-check",
    "ex00165-observation-clock-check",
    "ex00185-wrist-observation",
    "ex00185-pen-label-error",
    "particle-pour-region-classification",
}
PACKAGES = tuple(ROOT / "skills" / env / name / "0.1.0"
                 for env, names in (("real", REAL), ("sim", SIM)) for name in names)

# Verify adapter rejection and isolation inside a fresh interpreter, with
# source aliases deliberately occupied before the actual example runs.
ADAPTER_CHECK = """
import sys
import types
from pathlib import Path
from unittest.mock import patch
import yaml
import skill
import example

manifest = yaml.safe_load(Path('skill.yaml').read_text())
name = manifest['id']
alias = getattr(skill, 'MODULE', 'sdk65_sol_client').partition('.')[0]
aliases = {alias}
if name == 'liquid-observed-pour-sequence':
    aliases.add('tower_cap')
for value in aliases:
    sys.modules[value] = types.ModuleType(value)
before = {key: module for key, module in sys.modules.items()
          if key.partition('.')[0] in aliases}
path = sys.path[:]
bytecode = sys.dont_write_bytecode
example.main()
after = {key: module for key, module in sys.modules.items()
         if key.partition('.')[0] in aliases}
if before != after or path != sys.path or bytecode != sys.dont_write_bytecode:
    raise RuntimeError('Archived import scope leaked')
original_digest = manifest['source']['public_sha256']
manifest['source']['public_sha256'] = '0'*64
if name == 'ex00185-home-check':
    args = dict(guard=None, bus=None, r=None, obs=None, expected=None, counts=None)
elif name == 'ex00165-sdk-session':
    args = dict(runtime_dir='synthetic-runtime',
                source_root=Path(skill.ROOT)/'archive/source/65-real',
                expected_serial='test_offline_device')
else:
    args = {}
with patch.object(yaml, 'safe_load', return_value=manifest):
    try:
        skill.call(**args)
    except ValueError as exc:
        if 'Public source digest mismatch' not in str(exc):
            raise
    else:
        raise RuntimeError('Wrong source digest accepted')
if name == 'ex00185-reviewed-approach':
    manifest['source']['public_sha256'] = original_digest
    manifest['source']['interpolator_sha256'] = '0'*64
    with patch.object(yaml, 'safe_load', return_value=manifest):
        try:
            skill.call()
        except ValueError as exc:
            if 'Public source digest mismatch' not in str(exc):
                raise
        else:
            raise RuntimeError('Wrong interpolator digest accepted')
after = {key: module for key, module in sys.modules.items()
         if key.partition('.')[0] in aliases}
if after != before or path != sys.path or bytecode != sys.dont_write_bytecode:
    raise RuntimeError('Rejected digest changed import scope')
"""


class Batch2OfflineTests(unittest.TestCase):
    def run_example(self, package, args):
        proc = subprocess.run(
            [sys.executable, "-B", *args], cwd=package,
            env={**os.environ, "PYTHONDONTWRITEBYTECODE": "1"},
            capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(proc.returncode, 0, proc.stdout + proc.stderr)
        return json.loads(proc.stdout)

    def test_examples_both_modes(self):
        for package in PACKAGES:
            with self.subTest(skill=package.parent.name):
                normal = self.run_example(package, ["example.py"])
                optimized = self.run_example(package, ["-O", "example.py"])
                self.assertIs(normal["passed"], True)
                self.assertEqual(normal, optimized)
                evidence = json.loads((package / "evidence/validation.json").read_text())
                self.assertEqual(normal, evidence["observed_output"])
                self.assertEqual(optimized, evidence["optimized_observed_output"])

    def test_source_and_scope(self):
        for package in PACKAGES:
            name = package.parent.name
            with self.subTest(skill=name):
                manifest = yaml.safe_load((package / "skill.yaml").read_text())
                evidence = json.loads((package / "evidence/validation.json").read_text())
                source = manifest["source"]
                archive = ROOT / source["archive_path"]
                self.assertEqual(hashlib.sha256(archive.read_bytes()).hexdigest(),
                                 source["public_sha256"])
                self.assertEqual(source, evidence["source"])
                with self.assertRaisesRegex(ValueError, "Public source digest mismatch"):
                    capsule_loader.verified_source(archive, "0"*64)
                if name in PURE:
                    self.assertEqual(manifest["status"], "partial")
                    self.assertEqual(manifest["execution_status"], "offline-verified")
                    self.assertIs(manifest["runtime_verified"], True)
                    self.assertEqual(evidence["scope"], "offline-synthetic-example")
                else:
                    self.assertEqual(manifest["status"], "experimental")
                    self.assertEqual(manifest["execution_status"], "adapter-required")
                    self.assertIs(manifest["runtime_verified"], False)
                    self.assertEqual(evidence["scope"], "offline-mock-contract")
                self.assertIs(evidence["hardware_verified"], False)
                self.assertIs(evidence["original_simulation_verified"], False)
                self.assertTrue(manifest["coverage"]["untested"])

    def test_adapter_digest_and_scope(self):
        for package in PACKAGES:
            manifest = yaml.safe_load((package / "skill.yaml").read_text())
            if manifest["route"] != "source-adapter" and manifest["id"] != "ex00165-sdk-session":
                # Owner delegators are tested with the pinned client in their
                # fixture; extracted wrist geometry does not import its archive.
                continue
            with self.subTest(skill=manifest["id"]):
                result = self.run_example(package, ["-O", "-c", ADAPTER_CHECK])
                self.assertIs(result["passed"], True)


if __name__ == "__main__":
    unittest.main()
