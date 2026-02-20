"""
Data loading and preprocessing utilities.
"""

import pandas as pd
import numpy as np
from pathlib import Path


def load_csv(file_path):
    """Load CSV file into pandas DataFrame."""
    return pd.read_csv(file_path)


def save_csv(df, file_path):
    """Save DataFrame to CSV file."""
    Path(file_path).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(file_path, index=False)


def check_data_quality(df):
    """Perform basic data quality checks."""
    print("Data Quality Report:")
    print(f"Shape: {df.shape}")
    print(f"\nMissing Values:")
    print(df.isnull().sum())
    print(f"\nData Types:")
    print(df.dtypes)
    print(f"\nBasic Statistics:")
    print(df.describe())
    return df
