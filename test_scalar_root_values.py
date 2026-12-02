import unittest
from sanitize import sanitize


class ChangeTests(unittest.TestCase):
    def test_nested_removal_preserves_falsy_values_and_order(self):
        original = [None, False, 0, '', {'drop': 'discard', 'keep': None}]
        self.assertEqual(sanitize(original, {'drop'}), [None, False, 0, '', {'keep': None}])
        self.assertIsNone(sanitize(None, {'drop'}))
