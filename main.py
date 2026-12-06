"""Run the expense cleaning, analysis, CSV export, and chart generation."""
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd
from expense_analysis import clean_expenses, category_totals

ROOT = Path(__file__).resolve().parent

def main():
    input_file = ROOT / "expenses.csv"
    raw = pd.read_csv(input_file)
    cleaned = clean_expenses(raw)
    totals = category_totals(cleaned)

    cleaned.to_csv(ROOT / "clean.csv", index=False)
    totals.to_csv(ROOT / "category_totals.csv", index=False)

    plt.figure(figsize=(9, 5))
    plt.bar(totals["category"], totals["amount"])
    plt.title("Total Expenses by Category")
    plt.xlabel("Expense Category")
    plt.ylabel("Total Amount (INR)")
    plt.xticks(rotation=25, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.35)
    plt.tight_layout()
    plt.savefig(ROOT / "expense_by_category.png", dpi=160)
    plt.close()

    print(f"Original records: {len(raw)}")
    print(f"Cleaned records: {len(cleaned)}")
    print("\nCategory-wise expense totals (INR):")
    print(totals.to_string(index=False))
    print("\nGenerated: clean.csv, category_totals.csv, expense_by_category.png")

if __name__ == "__main__":
    main()
