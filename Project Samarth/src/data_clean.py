"""
data_clean.py  (Final Rainfall-Only Version)
--------------------------------------------
Cleans and standardizes the IMD rainfall dataset.
Auto-detects 'annual' column and converts it for analysis.
"""

import pandas as pd

def clean_rainfall(df: pd.DataFrame) -> pd.DataFrame:
    """
    Cleans and standardizes rainfall data for analysis.
    - Standardizes column names
    - Detects annual rainfall column automatically
    - Converts numeric columns
    """
    print("[INFO] 🧹 Cleaning rainfall dataset...")

    # Remove unnamed / empty columns
    df = df.loc[:, ~df.columns.str.contains('^Unnamed')]

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower().str.replace(" ", "_")

    # Auto-detect key columns
    rename_map = {}

    if "sub_division" in df.columns:
        rename_map["sub_division"] = "subdivision"
    if "annual" in df.columns:
        rename_map["annual"] = "annual_rainfall_mm"
    elif "total" in df.columns:
        rename_map["total"] = "annual_rainfall_mm"
    elif "rainfall" in df.columns:
        rename_map["rainfall"] = "annual_rainfall_mm"

    # Rename
    df = df.rename(columns=rename_map)

    # Drop rows missing essential fields
    df = df.dropna(subset=["year"]).reset_index(drop=True)

    # Convert to numeric types
    if "year" in df.columns:
        df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")
    if "annual_rainfall_mm" in df.columns:
        df["annual_rainfall_mm"] = pd.to_numeric(df["annual_rainfall_mm"], errors="coerce")

    print(f"[INFO] ✅ Cleaned rainfall dataset: {df.shape[0]} rows, {df.shape[1]} columns.")
    print(f"[INFO] 📊 Available columns: {list(df.columns)}")

    return df
