"""Run with Python 3.8+ from any directory. All fixtures live in temporary storage."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZIP_DEFLATED, ZipFile


SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "compare_release.py"


class ReleaseComparison(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.stage = self.root / "Staged files"
        self.stage.mkdir()
        self.archive = self.root / "release.zip"
        self.files = {"Top.gbr": b"T" * 70000, "Holes.drl": b"drill"}
        for name, data in self.files.items():
            (self.stage / name).write_bytes(data)

    def check(self, files, expected, *options):
        with ZipFile(self.archive, "w", ZIP_DEFLATED) as archive:
            for name, data in files.items():
                archive.writestr(name, data)
        before = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        result = subprocess.run(
            [sys.executable, "-B", str(SCRIPT), str(self.stage), str(self.archive), *options],
            cwd=self.root, capture_output=True, text=True,
        )
        self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
        after = {p: p.read_bytes() for p in self.root.rglob("*") if p.is_file()}
        self.assertEqual(before, after)
        return result.stdout + result.stderr

    def test_flat(self):
        self.check(self.files, 0)

    def test_wrapped(self):
        self.check({"Fab/" + n: b for n, b in self.files.items()}, 0, "--prefix", "Fab/")

    def test_prefix_keeps_other_members_visible(self):
        files = {"Fab/" + n: b for n, b in self.files.items()}
        files["old/file.gbr"] = b"old"
        report = self.check(files, 1, "--prefix", "Fab")
        self.assertIn("Extra in ZIP: old/file.gbr", report)

    def test_same_count_and_length(self):
        files = {"Top.gbr": self.files["Top.gbr"][:-1] + b"X", "Old.drl": b"drill"}
        report = self.check(files, 1)
        self.assertIn("Missing from ZIP: Holes.drl", report)
        self.assertIn("Extra in ZIP: Old.drl", report)
        self.assertIn("Different contents: Top.gbr", report)

    def test_case_collision(self):
        self.check({**self.files, "TOP.GBR": b"copy"}, 2)

    def test_ambiguous_entry(self):
        self.check({**self.files, "../old": b"outside"}, 2)

    def test_empty_staging(self):
        for p in self.stage.iterdir():
            p.unlink()
        self.check({}, 2)

    def test_archive_within_staging(self):
        self.archive = self.stage / "self.zip"
        self.check(self.files, 2)


if __name__ == "__main__":
    unittest.main()
