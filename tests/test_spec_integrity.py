"""Deliberate mutations must fail; the unmodified bootstrap must pass."""
from __future__ import annotations

import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.run_spec_tests import run
from scripts.verify_spec import MANIFEST, ROOT, SPEC, sha, validate


class SpecificationIntegrityTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name) / "candidate"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", ".venv", "__pycache__", ".idea"))
        self.trusted = Path(self.temp.name) / "trusted.json"
        shutil.copyfile(ROOT / MANIFEST, self.trusted)

    def mutate(self, path: str, before: str, after: str):
        target = self.root / path
        text = target.read_text(encoding="utf-8")
        self.assertIn(before, text)
        target.write_text(text.replace(before, after, 1), encoding="utf-8")

    def rejected(self, expected: str):
        self.assertTrue(any(expected in error for error in validate(self.root, self.trusted)), expected)

    def test_clean_candidate(self):
        self.assertEqual(validate(self.root, self.trusted), [])
        self.assertEqual(validate(self.root), [])

    def test_missing_section(self):
        self.mutate(SPEC, "## 7. Engineering regression testing", "### Engineering regression testing")
        self.rejected("sections 1–19")

    def test_removed_holding_tabs(self):
        self.mutate(SPEC, "- Holding tabs.\n", "")
        self.rejected("Section changed: SPEC-07")

    def test_removed_fixing_holes(self):
        self.mutate(SPEC, "- Deleted fixing holes.\n", "")
        self.rejected("Section changed: SPEC-08")

    def test_weakened_owner_approval(self):
        self.mutate(SPEC, "- Owner approval.", "- Optional owner approval.")
        self.rejected("Section changed: SPEC-14")

    def test_removed_pycharm_test_config(self):
        self.mutate(SPEC, "10. Run CAM simulation verification where supported.\n", "")
        self.rejected("Section changed: SPEC-03")

    def test_release_gate_weakened(self):
        self.mutate(SPEC, "- A required test fails or cannot run.", "- A required test may fail or skip.")
        self.rejected("Section changed: SPEC-11")

    def test_missing_spec(self):
        (self.root / SPEC).unlink()
        self.rejected("Missing or non-regular file")

    def test_missing_test_suite(self):
        (self.root / "tests/test_spec_integrity.py").unlink()
        self.rejected("Missing or non-regular file: tests/")

    def test_modified_verifier(self):
        self.mutate("scripts/verify_spec.py", "return int(bool(errors))", "return 0")
        self.rejected("Protected file changed: scripts/verify_spec.py")

    def test_modified_workflow(self):
        self.mutate(".github/workflows/spec-regression.yml", "python3 scripts/run_spec_tests.py", "true")
        self.rejected("Protected file changed: .github/workflows/spec-regression.yml")

    def test_modified_codeowners(self):
        self.mutate(".github/CODEOWNERS", "* @Richard-Gnitnub", "* @unapproved-reviewer")
        self.rejected("Protected file changed: .github/CODEOWNERS")

    def test_resealed_candidate_rejected(self):
        self.mutate(SPEC, "- Holding tabs.\n", "")
        lock = json.loads((self.root / MANIFEST).read_text())
        lock["files"][SPEC] = sha((self.root / SPEC).read_bytes())
        (self.root / MANIFEST).write_text(json.dumps(lock))
        self.rejected("Candidate lock differs from trusted base")

    def test_missing_manifest(self):
        (self.root / MANIFEST).unlink()
        self.rejected("Invalid or unavailable baseline")

    def test_duplicate_section(self):
        self.mutate(SPEC, "## 2. Development principles", "## 1. Development principles")
        self.rejected("sections 1–19")

    def test_missing_protected_inventory(self):
        lock = json.loads((self.root / MANIFEST).read_text())
        del lock["files"]["tests/test_spec_integrity.py"]
        (self.root / MANIFEST).write_text(json.dumps(lock))
        self.assertTrue(any("inventory changed" in error for error in validate(self.root)))

    def test_invalid_json(self):
        (self.root / MANIFEST).write_text("{")
        self.rejected("Invalid or unavailable baseline")

    def test_zero_discovery_rejected(self):
        self.assertNotEqual(run(unittest.TestSuite()), 0)

    def test_weakened_self_regression(self):
        self.mutate(SPEC, "- Keep mandatory checks fail-closed", "- Keep mandatory checks optional")
        self.rejected("Section changed: SPEC-19")


if __name__ == "__main__":
    unittest.main()
