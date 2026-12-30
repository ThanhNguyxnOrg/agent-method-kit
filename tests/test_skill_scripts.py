from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class SkillScriptTests(unittest.TestCase):
    def run_json_script(self, script: str, payload: dict) -> subprocess.CompletedProcess[str]:
        with tempfile.TemporaryDirectory() as tmp:
            input_path = Path(tmp) / "input.json"
            input_path.write_text(json.dumps(payload), encoding="utf-8")
            return subprocess.run(
                [sys.executable, str(ROOT / script), "--input", str(input_path)],
                cwd=ROOT, text=True, capture_output=True, check=False,
            )

    def test_plan_valid_dag(self) -> None:
        result = self.run_json_script("skills/execution-planning/scripts/validate_plan.py", {
            "goal": "ship", "tasks": [
                {"id": "a", "title": "A", "deliverable": "a", "depends_on": [], "verification": "test"},
                {"id": "b", "title": "B", "deliverable": "b", "depends_on": ["a"], "verification": "test"},
            ]
        })
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["execution_order"], ["a", "b"])

    def test_plan_cycle_fails(self) -> None:
        result = self.run_json_script("skills/execution-planning/scripts/validate_plan.py", {
            "goal": "ship", "tasks": [
                {"id": "a", "title": "A", "deliverable": "a", "depends_on": ["b"], "verification": "test"},
                {"id": "b", "title": "B", "deliverable": "b", "depends_on": ["a"], "verification": "test"},
            ]
        })
        self.assertEqual(result.returncode, 1)
        self.assertIn("cycle", result.stdout)

    def test_risk_matrix_scoring(self) -> None:
        result = self.run_json_script("skills/premortem-risk/scripts/risk_matrix.py", {
            "risks": [{"id": "R1", "probability": 4, "impact": 5}]
        })
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["risks"][0]["band"], "critical")

    def test_claim_ledger_rejects_unsupported_provenance(self) -> None:
        result = self.run_json_script("skills/evidence-verification/scripts/validate_claims.py", {
            "claims": [{"id": "C1", "text": "claim", "status": "supported", "sources": []}]
        })
        self.assertEqual(result.returncode, 1)
        self.assertIn("requires at least one source", result.stdout)

    def test_claim_ledger_accepts_structured_source(self) -> None:
        result = self.run_json_script("skills/evidence-verification/scripts/validate_claims.py", {
            "claims": [{"id": "C1", "text": "claim", "status": "supported", "sources": [
                {"title": "Source", "url": "https://example.com", "accessed_at": "2026-12-30", "excerpt": "Evidence"}
            ]}]
        })
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_rubric_fails_required_gate(self) -> None:
        result = self.run_json_script("skills/quality-rubric/scripts/score_rubric.py", {
            "threshold": 50, "criteria": [
                {"id": "security", "weight": 5, "score": 1, "evidence": "", "required": True, "minimum_score": 3}
            ]
        })
        self.assertEqual(result.returncode, 1)
        self.assertEqual(json.loads(result.stdout)["failed_gates"], ["security"])

    def test_rubric_passes_weighted_score(self) -> None:
        result = self.run_json_script("skills/quality-rubric/scripts/score_rubric.py", {
            "threshold": 75, "criteria": [
                {"id": "a", "weight": 3, "score": 4, "evidence": "test output", "required": True, "minimum_score": 3},
                {"id": "b", "weight": 1, "score": 3, "evidence": "review", "required": False}
            ]
        })
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual(json.loads(result.stdout)["status"], "passed")

    def test_problem_map_rejects_duplicate_ids(self) -> None:
        result = self.run_json_script("skills/problem-framing/scripts/validate_decomposition.py", {
            "outcome": "x", "scope": "y", "coverage_statement": "z", "out_of_scope": "n",
            "categories": [
                {"id": "a", "label": "A", "scope": "x", "overlap_check": "checked: none identified"},
                {"id": "a", "label": "B", "scope": "y", "overlap_check": "checked: none identified"}
            ]
        })
        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate category id", result.stdout)


if __name__ == "__main__":
    unittest.main()
