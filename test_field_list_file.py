import unittest
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


class ChangeTests(unittest.TestCase):
    def test_combines_a_field_file_with_an_explicit_flag(self):
        with TemporaryDirectory() as directory:
            names = Path(directory) / 'fields.txt'
            names.write_text('email\n\n', encoding='utf-8')
            command = [sys.executable, 'sanitize.py', 'examples/ticket.json', '--field-file', str(names), '--field', 'session_id']
            result = subprocess.run(command, cwd=Path(__file__).parent, check=True, text=True, capture_output=True)
        item = json.loads(result.stdout)['items'][0]
        self.assertNotIn('EMAIL', item)
        self.assertEqual(item['metadata'], {'category': 'account'})
