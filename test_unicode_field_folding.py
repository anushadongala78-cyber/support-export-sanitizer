import unittest
from sanitize import sanitize


class ChangeTests(unittest.TestCase):
    def test_casefold_matches_unicode_without_partial_key_matches(self):
        data = {'items': [{'Straße': 'remove', 'STRASSE_STATUS': 'keep'}]}
        self.assertEqual(sanitize(data, {'strasse'}), {'items': [{'STRASSE_STATUS': 'keep'}]})
