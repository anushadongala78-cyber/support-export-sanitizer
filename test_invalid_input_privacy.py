import unittest
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


class ChangeTests(unittest.TestCase):
    def test_malformed_input_is_not_echoed(self):
        with TemporaryDirectory() as temp:
            source = Path(temp) / 'fixture.json'
            source.write_text('{"notes":"DEMO_PRIVATE_MARKER"', encoding='utf-8')
            script = Path(__file__).with_name('sanitize.py')
            result = subprocess.run([sys.executable, str(script), str(source), '--field', 'email'],
                                    text=True, capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertEqual(result.stdout, '')
            self.assertNotIn('DEMO_PRIVATE_MARKER', result.stderr)
