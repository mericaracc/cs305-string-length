"""Check the output of python run.py using the standard library."""
import csv
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
OUTPUT = ROOT / 'my-run/results.csv'


class StringTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with OUTPUT.open(encoding='utf-8-sig', newline='') as file:
            cls.rows = list(csv.DictReader(file))

    def test_archive(self):
        expected_ids = [f"T{i:02}" for i in range(1, 13)]
        self.assertEqual(list(dict.fromkeys(row["ID"] for row in self.rows)), expected_ids)
        self.assertEqual(len(self.rows), 48)
        self.assertEqual(OUTPUT.read_bytes(), (ROOT / 'evidence/results.csv').read_bytes())

    def test_caron(self):
        rows = [row for row in self.rows if row['ID'] == 'T11']
        self.assertEqual(len(rows), 4)
        for row in rows:
            with self.subTest(language=row['Language']):
                self.assertEqual(row['First 3'], 'Mac')
                self.assertEqual(row['Reference first 3'], 'Mac\u030c')
                self.assertEqual(row['Graphemes'], '5')
                self.assertEqual(row['Equal'], 'False')
                self.assertEqual(row['NFC equal'], 'True')

    def test_joined_emoji(self):
        lengths = {'Python': '5', 'JavaScript': '7', 'C#': '7', 'C++': '13'}
        rows = [row for row in self.rows if row['ID'] == 'T12']
        self.assertCountEqual([row['Language'] for row in rows], lengths.keys())
        for row in rows:
            with self.subTest(language=row['Language']):
                self.assertEqual(row['Length'], lengths[row['Language']])
                self.assertEqual(row['Graphemes'], '3')
                self.assertEqual(row['Reference reverse'], 'B👩‍💻A')
                self.assertEqual(row['First 3 matches'], 'False')
                self.assertEqual(row['Reverse matches'], 'False')


class ReplayTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        shutil.copy(ROOT / 'run.py', self.root)
        for name in ('data', 'evidence'):
            shutil.copytree(ROOT / name, self.root / name)

    def replay(self):
        return subprocess.run([sys.executable, 'run.py', '--from-logs'],
                              cwd=self.root, capture_output=True, text=True)

    def test_changed_archive(self):
        archive = self.root / 'evidence/results.csv'
        archive.write_bytes(archive.read_bytes() + b'x')
        result = self.replay()
        self.assertEqual(result.returncode, 1)
        self.assertIn('Archived CSV match: False', result.stdout)

    def test_missing_archive(self):
        (self.root / 'evidence/results.csv').unlink()
        result = self.replay()
        self.assertEqual(result.returncode, 1)
        self.assertIn('Missing archive', result.stderr)


if __name__ == '__main__':
    unittest.main()
