import unittest
from sanitize import sanitize


class ChangeTests(unittest.TestCase):
    def test_exact_matching_preserves_other_spellings(self):
        data = {'items': [{'email': 'remove', 'EMAIL': 'keep'}]}
        self.assertEqual(sanitize(data, {'email'}, case_sensitive=True), {'items': [{'EMAIL': 'keep'}]})
