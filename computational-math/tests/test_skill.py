from __future__ import annotations

import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest

import numpy as np
import yaml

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
    def test_bundled_resource_links_resolve(self) -> None:
        entrypoint = SKILL_DIR / "SKILL.md"
        pending = [entrypoint]
        visited: set[Path] = set()
        linked: set[Path] = set()
        while pending:
            document = pending.pop()
            if document in visited:
                continue
            visited.add(document)
            text = document.read_text(encoding="utf-8")
            references = re.findall(
                r"\[[^\]\n]*\]\(([^)\s]+)\)|`([^`\n]+\.(?:md|py))`", text
            )
            for markdown_link, code_path in references:
                reference = markdown_link or code_path
                if re.match(r"[a-zA-Z][a-zA-Z0-9+.-]*:", reference):
                    continue
                relative_path = reference.split("#", 1)[0]
                if not relative_path:
                    continue
                target = (document.parent / relative_path).resolve()
                with self.subTest(document=document.name, reference=reference):
                    self.assertTrue(target.is_relative_to(SKILL_DIR), reference)
                    self.assertTrue(target.is_file(), reference)
                linked.add(target)
                if target.suffix == ".md":
                    pending.append(target)

        resources = set((SKILL_DIR / "references").glob("*.md"))
        resources.update(SCRIPTS_DIR.glob("*.py"))
        self.assertFalse(resources - linked, f"Unreachable resources: {resources - linked}")

    def test_interface_prompt_invokes_skill(self) -> None:
        metadata = yaml.safe_load(
            (SKILL_DIR / "agents" / "openai.yaml").read_text(encoding="utf-8")
        )
        frontmatter = yaml.safe_load(
            (SKILL_DIR / "SKILL.md").read_text(encoding="utf-8").split("---", 2)[1]
        )
        interface = metadata["interface"]
        self.assertIn(f"${frontmatter['name']}", interface["default_prompt"])
        self.assertTrue(interface["display_name"])
        self.assertGreaterEqual(len(interface["short_description"]), 25)
        self.assertLessEqual(len(interface["short_description"]), 64)

    def test_all_helpers_expose_help(self) -> None:
        for name in (
            "convergence_rates.py",
            "conservation_audit.py",
            "matrix_diagnostics.py",
        ):
            result = run_script(name, "--help")
            self.assertEqual(result.returncode, 0, result.stderr)


class ConvergenceRatesTests(unittest.TestCase):
    def test_reserved_scale_name_is_rejected_in_every_format(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "reserved.csv"
            path.write_text("orders,error\n0.5,0.25\n0.25,0.0625\n", encoding="utf-8")
            for output_format in ("markdown", "json", "csv"):
                with self.subTest(output_format=output_format):
                    result = run_script(
                        "convergence_rates.py", str(path),
                        "--scale", "orders", "--format", output_format,
                    )
                    self.assertEqual(result.returncode, 2, result.stderr)
                    self.assertIn("reserved", result.stderr)
                    self.assertEqual(result.stdout, "")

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
    def test_normalized_drift_is_independent_of_units(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "mass.csv"
            for magnitude in (1.0, 1e-31, 1e31):
                with self.subTest(magnitude=magnitude):
                    path.write_text(f"time,mass\n0,0\n1,{magnitude}\n", encoding="utf-8")
                    result = run_script("conservation_audit.py", str(path), "--format", "json")
                    self.assertEqual(result.returncode, 0, result.stderr)
                    summary = json.loads(result.stdout)["quantities"]["mass"]
                    self.assertEqual(summary["maximum_normalized_drift"], 1.0)
                    self.assertIsNone(summary["maximum_relative_drift"])

    def test_derived_overflow_is_a_clean_error(self) -> None:
        cases = (
            ("time,mass\n0,1e308\n1,-1e308\n", []),
            ("time,mass\n0,1e-308\n1,1e308\n", ["--relative-floor", "0"]),
            ("time,mass\n0,1\n1,2\n", [
                "--relative-tolerance", "1e308", "--expect", "conserved",
                "--fail-on-violation",
            ]),
        )
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "overflow.csv"
            for contents, options in cases:
                for output_format in ("markdown", "json"):
                    with self.subTest(contents=contents, output_format=output_format):
                        path.write_text(contents, encoding="utf-8")
                        result = run_script(
                            "conservation_audit.py", str(path), *options,
                            "--format", output_format,
                        )
                        self.assertEqual(result.returncode, 2, result.stderr)
                        self.assertIn("overflowed", result.stderr)
                        self.assertNotIn("Traceback", result.stderr)
                        self.assertEqual(result.stdout, "")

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
    def test_symmetry_diagnostic_is_independent_of_units(self) -> None:
        storage_types = ("dense", "sparse") if scipy is not None else ("dense",)
        with tempfile.TemporaryDirectory() as directory:
            for storage in storage_types:
                for magnitude in (1.0, 1e-200, 1e200):
                    with self.subTest(storage=storage, magnitude=magnitude):
                        matrix = magnitude * np.array([[2.0, 1.0], [0.0, 2.0]])
                        if storage == "sparse":
                            path = Path(directory) / "matrix.npz"
                            scipy.sparse.save_npz(path, scipy.sparse.csr_matrix(matrix))
                        else:
                            path = Path(directory) / "matrix.npy"
                            np.save(path, matrix)
                        result = run_script("matrix_diagnostics.py", str(path))
                        self.assertEqual(result.returncode, 0, result.stderr)
                        data = json.loads(result.stdout)
                        self.assertAlmostEqual(data["frobenius_norm"] / magnitude, 3.0)
                        self.assertAlmostEqual(
                            data["relative_symmetry_residual"], np.sqrt(2.0) / 3.0,
                        )
                        self.assertFalse(data["hermitian_within_tolerance"])
                        self.assertNotIn("cholesky_succeeded", data)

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
