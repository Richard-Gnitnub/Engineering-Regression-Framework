#!/usr/bin/env python3
"""Run the specification tests and fail if no tests are discovered."""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


def run(suite: unittest.TestSuite) -> int:
    if suite.countTestCases() == 0:
        print("FAIL: zero regression tests discovered", file=sys.stderr)
        return 1
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return int(not result.wasSuccessful() or bool(result.skipped) or bool(result.expectedFailures) or result.testsRun == 0)


if __name__ == "__main__":
    sys.exit(run(unittest.defaultTestLoader.discover(str(ROOT / "tests"))))
