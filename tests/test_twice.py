import importlib
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent


def _load_twice():
    root = str(REPO_ROOT)
    if root not in sys.path:
        sys.path.insert(0, root)
    module = importlib.import_module("twice")
    return module.twice


class A1(unittest.TestCase):
    """A1: Double a number."""

    def test_A1_twice_of_four_is_eight(self):
        twice = _load_twice()
        self.assertEqual(twice(4), 8)

    def test_A1_twice_of_zero_is_zero(self):
        twice = _load_twice()
        self.assertEqual(twice(0), 0)

    def test_A1_twice_of_negative_three_is_negative_six(self):
        twice = _load_twice()
        self.assertEqual(twice(-3), -6)


class B2(unittest.TestCase):
    """B2: Setup marker remains ready."""

    def test_B2_setup_marker_remains_ready(self):
        marker = REPO_ROOT / "setup.marker"
        self.assertTrue(marker.is_file(), "setup.marker is missing")
        self.assertEqual(marker.read_text(), "ready")


if __name__ == "__main__":
    unittest.main()
