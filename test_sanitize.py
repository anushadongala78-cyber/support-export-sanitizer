import unittest
from sanitize import sanitize


class SanitizeTests(unittest.TestCase):
    def test_removes_exact_nested_field_names_without_mutating_input(self):
        source = {'items': [{'EMAIL': 'sample', 'email_status': 'hidden', 'meta': {'token': 'sample'}}]}
        self.assertEqual(sanitize(source, {'email', 'token'}), {'items': [{'email_status': 'hidden', 'meta': {}}]})
        self.assertIn('EMAIL', source['items'][0])

    def test_free_text_is_left_for_manual_review(self):
        self.assertEqual(sanitize({'notes': 'email=sample'}, {'email'}), {'notes': 'email=sample'})
