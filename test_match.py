import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def run_match(path):
    return subprocess.run(
        [sys.executable, str(ROOT / "match.py"), str(path)],
        capture_output=True,
        text=True,
    )


class MatcherTests(unittest.TestCase):
    def test_reassigns_flexible_volunteer_to_fill_both_shifts(self):
        result = run_match(ROOT / "demo.json")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout), {
            "assignments": {"evening": "Dev", "morning": "Asha"},
            "unassigned": ["Kim"],
        })

    def test_duplicate_volunteer_rejected_without_output(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "duplicate.json"
            path.write_text(
                '[{"name":"Dev","shifts":[]},{"name":"Dev","shifts":["evening"]}]',
                encoding="utf-8",
            )
            result = run_match(path)
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, "")
        self.assertIn("duplicate volunteer: Dev", result.stderr)
