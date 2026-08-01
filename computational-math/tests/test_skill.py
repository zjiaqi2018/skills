from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

import numpy as np

try:
    import scipy.sparse
except ImportError:  # pragma: no cover - environment-dependent
    scipy = None  # type: ignore[assignment]


SKILL_DIR = Path(__file__).resolve().parents[1]
SCRIPTS_DIR = SKILL_DIR / "scripts"


def run_script(name: str, *arguments: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / name), *arguments],
        check=False,
        capture_output=True,
        text=True,
    )


class SkillIntegrityTests(unittest.TestCase):
    def test_main_prompt_stays_lean_and_routes_to_existing_files(self) -> None:
        text = (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8")
        self.assertLessEqual(len(text.split()), 775)
        referenced = set(
            re.findall(r"`(references/[^`]+\.md|scripts/[^`]+\.py)`", text)
        )
        self.assertTrue(referenced)
        for relative_path in referenced:
            self.assertTrue((SKILL_DIR / relative_path).is_file(), relative_path)
        self.assertIn("references/notation-and-definitions.md", text)
        self.assertIn("Do not deliver with an unused", text)
        self.assertIn("never rename them as", text)
        self.assertIn("do not name a short residual", text)
        self.assertIn("Do not rely on proximity", text)
        self.assertIn("Provisional target", text)
        self.assertIn("Default screen output to Unicode math", text)
        self.assertIn("Use TeX only on request", text)
        self.assertNotIn(r"\(\nabla", text)

    def test_rigor_contract_keeps_exact_statuses(self) -> None:
        text = (SKILL_DIR / "references" / "rigor-and-citations.md").read_text(
            encoding="utf-8"
        )
        statuses = (
            "Proof status: PROVED",
            "Proof status: FAILED",
            "Proof status: FAILED — claim disproved",
            "Proof status: FAILED AS STATED; PROVED UNDER ADDITIONAL CONDITIONS",
        )
        for status in statuses:
            self.assertIn(status, text)
        self.assertIn("notation-and-definitions.md", text)
        self.assertIn("own plain line", text)

    def test_notation_contract_keeps_hard_gates(self) -> None:
        text = (SKILL_DIR / "references" / "notation-and-definitions.md").read_text(
            encoding="utf-8"
        )
        self.assertLessEqual(len(text.split()), 550)
        self.assertRegex(text, r"every object assigned\s+notation one canonical symbol")
        self.assertIn("Any inline or displayed equality", text)
        self.assertIn("component/index convention", text)
        self.assertIn("missing a defining-equation label", text)
        self.assertIn("required later reference", text)
        self.assertIn(
            "Default chat, CLI, and direct responses to Unicode-screen mode", text
        )
        self.assertIn("φ", text)
        self.assertIn("x ∈ ℝⁿ ∖ {0}", text)
        self.assertIn("I(φ) := ∫₀¹ exp(−φx²) dx", text)
        self.assertIn("permission for screen TeX", text)
        self.assertRegex(text, r"Keep program\s+identifiers and file syntax valid")

    def test_interface_prompt_invokes_skill(self) -> None:
        text = (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
        self.assertIn("$computational-math", text)
        self.assertIn("Unicode math on screen", text)

    def test_regular_instructions_do_not_teach_tex_screen_math(self) -> None:
        paths = [SKILL_DIR / "SKILL.md"]
        paths.extend(
            path
            for path in (SKILL_DIR / "references").glob("*.md")
            if path.name != "notation-and-definitions.md"
        )
        for path in paths:
            text = path.read_text(encoding="utf-8")
            for forbidden in (r"\(", r"\[", r"\phi", r"\frac", r"\begin{"):
                self.assertNotIn(forbidden, text, f"{path.name}: {forbidden}")

    def test_all_helpers_expose_help(self) -> None:
        for name in (
            "convergence_rates.py",
            "conservation_audit.py",
            "matrix_diagnostics.py",
        ):
            result = run_script(name, "--help")
            self.assertEqual(result.returncode, 0, result.stderr)


class ConvergenceRatesTests(unittest.TestCase):
    def test_second_order_data(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "rates.csv"
            path.write_text(
                "h,l2\n0.5,0.25\n0.25,0.0625\n0.125,0.015625\n",
                encoding="utf-8",
            )
            result = run_script(
                "convergence_rates.py",
                str(path),
                "--format",
                "json",
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["scale_direction"], "decreasing")
        self.assertAlmostEqual(data["fitted_orders"]["l2"], 2.0)
        self.assertAlmostEqual(data["fit_r_squared"]["l2"], 1.0)
        self.assertAlmostEqual(data["rows"][1]["orders"]["l2"], 2.0)

    def test_missing_cell_is_a_clean_input_error(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "missing.csv"
            path.write_text("h,l2\n0.5,0.25\n0.25\n", encoding="utf-8")
            result = run_script("convergence_rates.py", str(path))
        self.assertEqual(result.returncode, 2)
        self.assertIn("missing or not numeric", result.stderr)
        self.assertNotIn("Traceback", result.stderr)

    def test_nonmonotone_scales_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "unordered.csv"
            path.write_text(
                "h,l2\n0.5,0.25\n0.25,0.0625\n0.4,0.16\n",
                encoding="utf-8",
            )
            result = run_script("convergence_rates.py", str(path))
        self.assertEqual(result.returncode, 2)
        self.assertIn("strictly monotone", result.stderr)

    def test_extreme_scales_do_not_overflow_ratios(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "extreme.csv"
            path.write_text(
                "h,error\n1e308,1e308\n1e-308,1e-308\n",
                encoding="utf-8",
            )
            result = run_script(
                "convergence_rates.py",
                str(path),
                "--format",
                "json",
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertAlmostEqual(data["rows"][1]["orders"]["error"], 1.0)

    def test_duplicate_headers_are_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "duplicate.csv"
            path.write_text("h,error,error\n1,1,1\n0.5,0.5,0.5\n", encoding="utf-8")
            result = run_script("convergence_rates.py", str(path))
        self.assertEqual(result.returncode, 2)
        self.assertIn("duplicate column", result.stderr)


class ConservationAuditTests(unittest.TestCase):
    def test_nonincreasing_expectation_passes(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "energy.csv"
            path.write_text("time,energy\n0,1\n1,0.9\n2,0.8\n", encoding="utf-8")
            result = run_script(
                "conservation_audit.py",
                str(path),
                "--expect",
                "nonincreasing",
                "--fail-on-violation",
                "--format",
                "json",
            )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(json.loads(result.stdout)["overall_pass"])

    def test_trend_violation_can_fail_the_command(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "energy.csv"
            path.write_text("time,energy\n0,1\n1,0.9\n2,0.95\n", encoding="utf-8")
            result = run_script(
                "conservation_audit.py",
                str(path),
                "--expect",
                "nonincreasing",
                "--absolute-tolerance",
                "0.01",
                "--fail-on-violation",
                "--format",
                "json",
            )
        self.assertEqual(result.returncode, 1, result.stderr)
        self.assertFalse(json.loads(result.stdout)["overall_pass"])

    def test_nonmonotone_time_is_rejected_by_default(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "time.csv"
            path.write_text("time,mass\n0,1\n2,1\n1,1\n", encoding="utf-8")
            result = run_script("conservation_audit.py", str(path))
        self.assertEqual(result.returncode, 2)
        self.assertIn("strictly increasing", result.stderr)


class MatrixDiagnosticsTests(unittest.TestCase):
    def test_dense_spd_matrix(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "matrix.npy"
            np.save(path, np.array([[2.0, -1.0], [-1.0, 2.0]]))
            result = run_script("matrix_diagnostics.py", str(path))
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertTrue(data["hermitian_within_tolerance"])
        self.assertTrue(data["cholesky_succeeded"])
        self.assertTrue(data["finite_condition_number"])

    def test_single_csv_row_remains_two_dimensional(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "row.csv"
            path.write_text("1,2,3\n", encoding="utf-8")
            result = run_script("matrix_diagnostics.py", str(path))
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(json.loads(result.stdout)["shape"], [1, 3])

    def test_norm_overflow_returns_a_clean_diagnostic(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "large.npy"
            np.save(path, np.array([[1e308, 1e308], [1e308, 1e308]]))
            result = run_script("matrix_diagnostics.py", str(path))
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertIsNone(data["frobenius_norm"])
        self.assertIn("rescale", data["advanced_diagnostics_skipped"])

    @unittest.skipIf(scipy is None, "SciPy is unavailable")
    def test_one_by_one_sparse_spectrum(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "matrix.npz"
            scipy.sparse.save_npz(path, scipy.sparse.csr_matrix([[3.0]]))
            result = run_script("matrix_diagnostics.py", str(path))
        self.assertEqual(result.returncode, 0, result.stderr)
        data = json.loads(result.stdout)
        self.assertEqual(data["estimated_smallest_eigenvalues"], [3.0])
        self.assertTrue(data["likely_positive_definite"])


if __name__ == "__main__":
    unittest.main()
