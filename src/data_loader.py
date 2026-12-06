"""Load the raw Xente transaction data."""

from pathlib import Path

import pandas as pd

REQUIRED_COLUMNS = [
    "TransactionId",
    "CustomerId",
    "Amount",
    "Value",
    "TransactionStartTime",
    "FraudResult",
]


def load_transactions(path: str | Path) -> pd.DataFrame:
    """Read the transactions CSV and parse the timestamp column.

    Raises FileNotFoundError if the file is missing, and ValueError if any
    column the project depends on is absent.
    """
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(
            f"{path} not found. Download data.csv from Kaggle into data/raw/."
        )

    df = pd.read_csv(path)

    missing = [col for col in REQUIRED_COLUMNS if col not in df.columns]
    if missing:
        raise ValueError(f"Missing required columns: {missing}")

    df["TransactionStartTime"] = pd.to_datetime(df["TransactionStartTime"])
    return df
