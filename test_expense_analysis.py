"""Unit tests for normal and boundary cases."""
import unittest
import pandas as pd
from expense_analysis import clean_expenses, category_totals

class ExpenseAnalysisTests(unittest.TestCase):
    def setUp(self):
        self.sample = pd.DataFrame([
            ["A1", "2026-11-01", "Food", 100, "Meal"],
            ["A2", None, None, None, None],
            ["A1", "2026-11-01", "Food", 100, "Meal"],
            ["A3", "2026-11-02", "Travel", -20, "Invalid negative"],
        ], columns=["expense_id", "date", "category", "amount", "description"])

    def test_normal_cleaning_removes_duplicate_and_negative(self):
        result = clean_expenses(self.sample)
        self.assertEqual(len(result), 2)
        self.assertTrue((result["amount"] >= 0).all())

    def test_missing_values_are_filled(self):
        result = clean_expenses(self.sample)
        missing_row = result.loc[result["expense_id"] == "A2"].iloc[0]
        self.assertEqual(missing_row["category"], "Uncategorized")
        self.assertEqual(missing_row["date"], "Not provided")
        self.assertEqual(missing_row["description"], "No description")
        self.assertEqual(missing_row["amount"], 100.0)

    def test_category_totals(self):
        result = clean_expenses(self.sample)
        totals = category_totals(result)
        food_total = totals.loc[totals["category"] == "Food", "amount"].iloc[0]
        self.assertEqual(food_total, 100.0)

    def test_empty_dataset_boundary(self):
        with self.assertRaises(ValueError):
            clean_expenses(pd.DataFrame())

    def test_missing_required_column_boundary(self):
        incomplete = self.sample.drop(columns=["description"])
        with self.assertRaises(ValueError):
            clean_expenses(incomplete)

    def test_no_valid_amount_boundary(self):
        invalid = self.sample.iloc[[1]].copy()
        with self.assertRaises(ValueError):
            clean_expenses(invalid)

if __name__ == "__main__":
    unittest.main(verbosity=2)
