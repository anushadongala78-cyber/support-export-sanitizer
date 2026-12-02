from pathlib import Path
import subprocess
import sys
import unittest


class MissingInputTests(unittest.TestCase):
    def test_missing_file_fails_without_writing_output(self):
        result = subprocess.run(
            [sys.executable, 'sanitize.py', 'missing.json', '--field', 'email'],
            cwd=Path(__file__).resolve().parent,
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 2)
        self.assertEqual(result.stdout, '')
        self.assertTrue(result.stderr.strip())
