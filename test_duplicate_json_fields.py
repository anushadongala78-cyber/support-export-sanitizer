import unittest
import json
from sanitize import unique_fields


class ChangeTests(unittest.TestCase):
    def test_duplicate_nested_keys_are_rejected(self):
        with self.assertRaisesRegex(ValueError, 'duplicate JSON field'):
            json.loads('{"items":[{"contact":"first","contact":"second"}]}', object_pairs_hook=unique_fields)
