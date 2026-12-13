import unittest
from src.triage import triage


class TriageTests(unittest.TestCase):
    def test_missing_column(self):
        result = triage({'model': 'orders', 'error': 'Unrecognized name: total'})
        self.assertIn('schema mismatch', result['hypothesis'])
        self.assertTrue(result['requires_human_approval'])
        self.assertEqual(result['confidence'], 'unverified')

    def test_unknown_error(self):
        result = triage({'model': 'orders', 'error': 'Unexpected failure'})
        self.assertEqual(result['hypothesis'], 'Unknown failure category')
        self.assertTrue(result['requires_human_approval'])

    def test_example_contract(self):
        import json
        from pathlib import Path
        examples = Path(__file__).resolve().parents[1] / 'examples'
        incident = json.loads((examples / 'missing_column.json').read_text())
        expected = json.loads((examples / 'missing_column.expected.json').read_text())
        self.assertEqual(triage(incident), expected)
