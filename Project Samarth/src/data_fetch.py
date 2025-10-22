"""
data_fetch.py  (Rainfall-Only Version)
--------------------------------------
Loads rainfall data directly from a local CSV file (offline mode).
No crop data or API dependencies required.

Author: Ruhani Bhatia
Project: Samarth (Rainfall Intelligence Prototype)
"""

import pandas as pd
import os


# 🗂️ Path to your local rainfall dataset
RAINFALL_CSV_PATH = r"C:\Users\ruhan\Downloads\Sub_Division_IMD_2017.csv"


def load_rainfall():
    """
    Loads rainfall dataset from a local CSV file.
    Ensures traceability by tagging the data source.
    """
    if not os.path.exists(RAINFALL_CSV_PATH):
        raise FileNotFoundError(f"Rainfall CSV not found at: {RAINFALL_CSV_PATH}")

    print(f"[INFO] 📁 Loading rainfall data from local file:\n{RAINFALL_CSV_PATH}")
    df = pd.read_csv(RAINFALL_CSV_PATH)

    # Add metadata column for traceability
    df["source_url"] = "Local File: Sub_Division_IMD_2017.csv"
    print(f"[INFO] ✅ Loaded {len(df)} rainfall records successfully.")
    return df


def load_all(api_key=None):
    """
    Unified loader for rainfall-only version.
    Returns:
        rainfall_df (DataFrame)
        crop_df (None placeholder for compatibility)
    """
    rainfall_df = load_rainfall()
    crop_df = None
    return rainfall_df, crop_df
