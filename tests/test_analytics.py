import tempfile
import unittest
from pathlib import Path
from analytics import summarize


class AnalyticsTests(unittest.TestCase):
    def test_sample(self):
        result = {row['stand']: row for row in summarize(Path(__file__).resolve().parents[1] / 'data/example.csv')}
        self.assertEqual(result['North']['available'], 100)
        self.assertEqual(result['North']['unavailable_pct'], 90.0)
        self.assertEqual(result['North']['mean_available_price_eur'], 23.0)

    def test_invalid_capacity(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'invalid.csv'
            path.write_text('stand,block,commercial_capacity,available,price_eur\nNorth,N01,10,11,20\n')
            with self.assertRaises(ValueError):
                summarize(path)

    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / 'duplicate.csv'
            path.write_text('stand,block,commercial_capacity,available,price_eur\nNorth,N01,10,3,20\nNorth,N01,10,3,20\n')
            with self.assertRaises(ValueError):
                summarize(path)
