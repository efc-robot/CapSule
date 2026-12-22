"""Exercise the documented shared computations in isolated offline processes."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import unittest

import yaml

ROOT = Path(__file__).resolve().parents[1]
SKILLS = (
    "ex001-board-relative-height",
    "ex001-paired-feedback-phase",
    "joint-angle-legal-representative",
    "liquid-boundary-readback",
    "parallel-grasp-edge-measure",
    "tower-contact-veto",
    "tower-evidence-packet-check",
    "tower-grip-aperture-check",
    "trajectory-rrt-parameterize",
    "wrist-servo-decision",
    "wrist-servo-reading-fusion",
)
EXTRACTED = {
    "tower-contact-veto",
    "tower-evidence-packet-check",
    "tower-grip-aperture-check",
}

# Run from each package so the example uses the actual public skill.py entry.
# Test both success and digest rejection with pre-existing canonical aliases.
LOADER_CHECK = """
import sys
import types
from pathlib import Path
from unittest.mock import patch
import yaml
import skill
import example

alias = skill.MODULE.partition('.')[0]
marker = types.ModuleType(alias)
sys.modules[alias] = marker
roots = {p.stem for p in skill.PACKAGE_ROOT.iterdir()
         if p.suffix == '.py' or p.is_dir()}
roots.add(alias)
def relevant():
    return {name: module for name, module in sys.modules.items()
            if name.partition('.')[0] in roots
            or (name.startswith('_capsule_') and name != '_capsule_shared_loader')}
before = relevant()
path = sys.path[:]
bytecode = sys.dont_write_bytecode
example.main()
if relevant() != before or sys.path != path or sys.dont_write_bytecode != bytecode:
    raise RuntimeError('Archive import aliases or path leaked after successful call')

manifest = yaml.safe_load(Path('skill.yaml').read_text())
manifest['source']['public_sha256'] = '0' * 64
with patch.object(yaml, 'safe_load', return_value=manifest):
    try:
        skill.call()
    except ValueError as exc:
        if 'Public source digest mismatch' not in str(exc):
            raise
    else:
        raise RuntimeError('Wrong source digest accepted')
if relevant() != before or sys.path != path or sys.dont_write_bytecode != bytecode:
    raise RuntimeError('Archive import aliases or path leaked after digest rejection')
"""


class SharedOfflineTests(unittest.TestCase):
    def package(self, skill):
        return ROOT / "skills" / "shared" / skill / "0.1.0"

    def run_process(self, args, cwd=ROOT):
        result = subprocess.run(
            [sys.executable, "-B", *args], cwd=cwd,
            capture_output=True, text=True, timeout=60,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        return json.loads(result.stdout)

    def test_examples_normal_and_optimized(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                package = self.package(skill)
                evidence = json.loads((package / "evidence/validation.json").read_text())
                outputs = {}
                for mode, flags in (("normal", []), ("optimized", ["-O"])):
                    with self.subTest(mode=mode):
                        outputs[mode] = self.run_process(
                            [*flags, str(package / "example.py")]
                        )
                        self.assertIs(outputs[mode]["passed"], True)
                self.assertEqual(outputs["normal"], outputs["optimized"])
                if skill != "parallel-grasp-edge-measure":
                    self.assertEqual(outputs["normal"], evidence["observed_output"])
                else:
                    # OpenCV fitting can vary slightly between supported builds.
                    # The example itself enforces the geometric tolerances.
                    self.assertIsNone(outputs["normal"]["blank"])
                    self.assertIsNone(outputs["normal"]["too_wide"])
                self.assertEqual(evidence["observed_output"],
                                 evidence["optimized_observed_output"])

    def test_source_digests_and_coverage(self):
        for skill in SKILLS:
            with self.subTest(skill=skill):
                package = self.package(skill)
                manifest = yaml.safe_load((package / "skill.yaml").read_text())
                evidence = json.loads((package / "evidence/validation.json").read_text())
                source = manifest["source"]
                actual = hashlib.sha256((ROOT / source["archive_path"]).read_bytes()).hexdigest()
                self.assertEqual(actual, source["public_sha256"])
                self.assertEqual(evidence["source"], source)
                self.assertEqual(manifest["status"], "partial")
                self.assertEqual(manifest["execution_status"], "offline-verified")
                self.assertIs(manifest["runtime_verified"], True)
                self.assertIs(evidence["live_hardware_verified"], False)
                self.assertIs(evidence["original_simulation_verified"], False)
                self.assertTrue(manifest["coverage"]["untested"])

    def test_pinned_loaders_restore_aliases_and_reject_wrong_digest(self):
        for skill in SKILLS:
            if skill in EXTRACTED:
                # Extracted entrypoints deliberately do not load the host archive.
                continue
            with self.subTest(skill=skill):
                output = self.run_process(["-O", "-c", LOADER_CHECK], self.package(skill))
                self.assertIs(output["passed"], True)


if __name__ == "__main__":
    unittest.main()
