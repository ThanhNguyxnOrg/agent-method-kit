from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class ToolingTests(unittest.TestCase):
    def run_script(self, script: str, *args: str) -> subprocess.CompletedProcess[str]:
        return subprocess.run(
            [sys.executable, str(ROOT / script), *args],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )

    def test_validate_suite_passes(self) -> None:
        result = self.run_script("tools/validate_suite.py")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_catalog_lists_nine_skills(self) -> None:
        result = self.run_script("tools/build_catalog.py")
        self.assertEqual(result.returncode, 0, result.stderr)
        payload = json.loads(result.stdout)
        self.assertGreaterEqual(len(payload["skills"]), 9)

    def test_compare_runs_detects_regression_and_gain(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "base.json"
            treat = Path(tmp) / "treat.json"
            base.write_text(json.dumps({"tasks": [
                {"task_id": "a", "success": True},
                {"task_id": "b", "success": False},
            ]}), encoding="utf-8")
            treat.write_text(json.dumps({"tasks": [
                {"task_id": "a", "success": False},
                {"task_id": "b", "success": True},
            ]}), encoding="utf-8")
            result = self.run_script("tools/compare_runs.py", str(base), str(treat))
            self.assertEqual(result.returncode, 0, result.stderr)
            payload = json.loads(result.stdout)
            self.assertEqual(payload["delta_percentage_points"], 0)
            self.assertEqual(payload["improved_tasks"], 1)
            self.assertEqual(payload["regressed_tasks"], 1)


if __name__ == "__main__":
    unittest.main()
