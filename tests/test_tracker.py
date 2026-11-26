import unittest

from src import Tracker


class TrackerTests(unittest.TestCase):
    def test_valid_month(self):
        self.assertTrue(Tracker.valid_month("2026-11"))

    def test_invalid_month_format(self):
        self.assertFalse(Tracker.valid_month("11-2026"))
        self.assertFalse(Tracker.valid_month("2026-13"))

    def test_balance_and_totals(self):
        record = {
            "month": "2026-11",
            "allowance": 1000,
            "expenses": [
                {"category": "Meals", "amount": 250},
                {"category": "Transport", "amount": 125.50},
                {"category": "Meals", "amount": 24.50},
            ],
        }

        result = Tracker.analyze(record)
        self.assertEqual(result["total"], 400)
        self.assertEqual(result["balance"], 600)
        self.assertEqual(result["savings_pct"], 60)
        self.assertEqual(result["category_totals"]["Meals"], 274.50)
        self.assertEqual(result["suggestion"], 500)

    def test_overspend(self):
        record = {
            "allowance": 500,
            "expenses": [{"category": "Study", "amount": 600}],
        }
        result = Tracker.analyze(record)
        self.assertEqual(result["extra"], 100)
        self.assertEqual(result["suggestion"], 610)

    def test_zero_allowance(self):
        record = {"allowance": 0, "expenses": []}
        result = Tracker.analyze(record)
        self.assertEqual(result["savings_pct"], 0)
        self.assertEqual(result["suggestion"], 0)

    def test_empty_expenses(self):
        record = {"allowance": 500, "expenses": []}
        result = Tracker.analyze(record)
        self.assertEqual(result["total"], 0)
        self.assertEqual(result["balance"], 500)
        self.assertEqual(result["category_totals"], {})


if __name__ == "__main__":
    unittest.main()
