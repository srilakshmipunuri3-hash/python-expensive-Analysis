"""Cleaning functions for the fictional expense dataset."""
import numpy as np
import pandas as pd

REQUIRED_COLUMNS = {"expense_id", "date", "category", "amount", "description"}

def clean_expenses(data: pd.DataFrame) -> pd.DataFrame:
    """Validate, remove duplicate/invalid rows, and fill missing values."""
    if data is None or data.empty:
        raise ValueError("Input dataset is empty.")

    missing_columns = REQUIRED_COLUMNS - set(data.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {', '.join(sorted(missing_columns))}")

    cleaned = data.copy()
    cleaned = cleaned.drop_duplicates()

    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")
    # Negative expenses are invalid in this simple spending-only example.
    cleaned = cleaned.loc[cleaned["amount"].isna() | (cleaned["amount"] >= 0)].copy()

    cleaned["category"] = cleaned["category"].astype("string").str.strip()
    cleaned["category"] = cleaned["category"].replace("", pd.NA).fillna("Uncategorized")

    cleaned["date"] = cleaned["date"].astype("string").str.strip()
    cleaned["date"] = cleaned["date"].replace("", pd.NA).fillna("Not provided")

    cleaned["description"] = cleaned["description"].astype("string").str.strip()
    cleaned["description"] = cleaned["description"].replace("", pd.NA).fillna("No description")

    # Impute missing/non-numeric amounts using the median of valid non-negative amounts.
    valid_amounts = cleaned["amount"].dropna()
    if valid_amounts.empty:
        raise ValueError("No valid non-negative amount is available for imputation.")
    median_amount = float(np.median(valid_amounts.to_numpy(dtype=float)))
    cleaned["amount"] = cleaned["amount"].fillna(median_amount).astype(float)

    cleaned = cleaned.reset_index(drop=True)
    return cleaned

def category_totals(cleaned: pd.DataFrame) -> pd.DataFrame:
    """Return category-wise expense totals in descending order."""
    if cleaned is None or cleaned.empty:
        raise ValueError("No cleaned expense records available for analysis.")
    totals = (cleaned.groupby("category", as_index=False)["amount"]
              .sum()
              .sort_values("amount", ascending=False)
              .reset_index(drop=True))
    return totals
