import unittest
import json
from pathlib import Path
import subprocess
import sys


class ChangeTests(unittest.TestCase):
    def test_count_is_separate_from_sanitized_document(self):
        command = [sys.executable, 'sanitize.py', 'examples/ticket.json', '--field', 'email',
                   '--field', 'session_id', '--report-count']
        result = subprocess.run(command, cwd=Path(__file__).parent, check=True, text=True, capture_output=True)
        self.assertEqual(json.loads(result.stderr), {'removed_fields': 2})
        self.assertEqual(json.loads(result.stdout)['items'][0]['metadata'], {'category': 'account'})
