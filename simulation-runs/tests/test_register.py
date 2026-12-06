from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().parents[1] / "scripts/register.py"


class RegisterTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.workspace = Path(directory.name)
        self.registry = self.workspace / "simulation-register"

    def bundle(self, run_id):
        bundle = self.workspace / run_id
        bundle.mkdir()
        (bundle / "run.md").write_text(
            f"---\ntitle: {run_id}\nproject: test\nstatus: running\n---\n", encoding="utf-8"
        )
        (bundle / "input.prm").write_text("dt = 0.125\n", encoding="utf-8")
        return bundle

    def invoke(self, *args, cwd=None):
        return subprocess.run(
            [sys.executable, str(SCRIPT), "--registry", str(self.registry), *args],
            cwd=cwd, capture_output=True, text=True,
        )

    def test_concurrent_additions_and_retries_preserve_both_snapshots(self):
        bundles = [self.bundle("case-a"), self.bundle("case-b")]
        with ThreadPoolExecutor(max_workers=2) as pool:
            jobs = [pool.submit(self.invoke, "--add", ".", cwd=bundle) for bundle in bundles]
            for job in jobs:
                result = job.result()
                self.assertEqual(result.returncode, 0, result.stderr)
        index = self.registry / "RUNS.md"
        original = index.read_bytes()
        for bundle in bundles:
            self.assertIn(f"(runs/{bundle.name}/run.md)", original.decode())
            self.assertEqual(self.invoke("--add", str(bundle)).returncode, 0)
        (bundles[0] / "input.prm").write_text("dt = 1\n", encoding="utf-8")
        self.assertNotEqual(self.invoke("--add", str(bundles[0])).returncode, 0)
        self.assertEqual(index.read_bytes(), original)
        self.assertEqual((self.registry / "runs/case-a/input.prm").read_text(), "dt = 0.125\n")

    def test_status_refresh_and_invalid_record(self):
        first = self.bundle("case-a")
        self.assertEqual(self.invoke("--add", str(first)).returncode, 0)
        record = self.registry / "runs/case-a/run.md"
        record.write_text(record.read_text().replace("running", "completed"))
        self.assertNotEqual(self.invoke("--check").returncode, 0)
        self.assertEqual(self.invoke().returncode, 0)
        self.assertEqual(self.invoke("--check").returncode, 0)
        self.assertIn("completed", (self.registry / "RUNS.md").read_text())
        record.write_text("incomplete frontmatter\n")
        second = self.bundle("case-b")
        self.assertNotEqual(self.invoke("--add", str(second)).returncode, 0)
        self.assertFalse((self.registry / "runs/case-b").exists())


if __name__ == "__main__":
    unittest.main()
