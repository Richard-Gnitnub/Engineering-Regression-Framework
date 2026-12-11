#!/usr/bin/env python3
"""Fail-closed, dependency-free bootstrap specification integrity verifier."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = Path("regression/r01-lock.json")
SPEC = "docs/BUILD_PROMPT_R01.md"
REQUIRED_FILES = frozenset({
    SPEC, "AGENTS.md", ".github/CODEOWNERS", ".github/workflows/spec-regression.yml",
    "scripts/verify_spec.py", "scripts/run_spec_tests.py", "tests/test_spec_integrity.py", "LICENSE",
    ".run/Verify specification.run.xml", ".run/Specification regression tests.run.xml",
})
DIGEST = re.compile(r"[0-9a-f]{64}\Z")
HEADING = re.compile(r"^## (\d+)\. (.+)$", re.MULTILINE)


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sections(data: bytes) -> dict[str, dict[str, str]]:
    text = data.decode("utf-8")
    headings = list(HEADING.finditer(text))
    if [int(match.group(1)) for match in headings] != list(range(1, 20)):
        raise ValueError("Specification must contain sections 1–19 exactly once, in order")
    return {
        f"SPEC-{int(match.group(1)):02d}": {
            "heading": match.group(2),
            "sha256": sha(text[match.start():headings[i + 1].start() if i + 1 < len(headings) else len(text)].encode("utf-8")),
        }
        for i, match in enumerate(headings)
    }


def read_json(path: Path) -> dict:
    def unique(pairs):
        result = {}
        for key, value in pairs:
            if key in result:
                raise ValueError(f"Duplicate manifest key: {key}")
            result[key] = value
        return result
    obj = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(obj, dict):
        raise ValueError("Manifest must be an object")
    return obj


def validate(root: Path, trusted_manifest: Path | None = None) -> list[str]:
    """Use the base-revision manifest when available, never silently reseal."""
    errors: list[str] = []
    try:
        candidate = read_json(root / MANIFEST)
        lock = read_json(trusted_manifest) if trusted_manifest else candidate
        if trusted_manifest and candidate != lock:
            errors.append("Candidate lock differs from trusted base; owner-controlled baseline change required")
        if set(lock) != {"version", "status", "files", "sections"} or lock["version"] != "R01" or lock["status"] != "candidate-owner-review-required":
            raise ValueError("Unexpected manifest fields, version or status")
        files = lock["files"]
        if not isinstance(files, dict) or set(files) != REQUIRED_FILES:
            raise ValueError("Required protected file inventory changed")
        for name, expected in sorted(files.items()):
            if not isinstance(expected, str) or not DIGEST.fullmatch(expected):
                raise ValueError(f"Invalid digest: {name}")
            target = root / name
            if target.is_symlink() or not target.is_file():
                errors.append(f"Missing or non-regular file: {name}")
                continue
            if sha(target.read_bytes()) != expected:
                errors.append(f"Protected file changed: {name}")
        try:
            observed = sections((root / SPEC).read_bytes())
            recorded = lock["sections"]
            if not isinstance(recorded, dict) or set(observed) != set(recorded):
                errors.append("Section inventory changed")
            else:
                for key, value in observed.items():
                    if value != recorded[key]:
                        errors.append(f"Section changed: {key} ({value['heading']})")
        except (OSError, UnicodeError, ValueError) as exc:
            errors.append(str(exc))
    except (OSError, ValueError, TypeError, KeyError) as exc:
        errors.append(f"Invalid or unavailable baseline: {exc}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    parser.add_argument("--trusted-manifest", type=Path)
    args = parser.parse_args()
    errors = validate(args.root.resolve(), args.trusted_manifest)
    print(json.dumps({"check": "specification-integrity", "status": "FAIL" if errors else "PASS", "python": sys.version.split()[0], "trusted_base_used": bool(args.trusted_manifest), "errors": errors}, indent=2))
    return int(bool(errors))


if __name__ == "__main__":
    sys.exit(main())
