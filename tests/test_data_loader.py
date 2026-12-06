import pandas as pd
import pytest

from src.data_loader import load_transactions


def write_csv(tmp_path, rows):
    """Write a small fake transactions file and return its path."""
    path = tmp_path / "data.csv"
    pd.DataFrame(rows).to_csv(path, index=False)
    return path


VALID_ROW = {
    "TransactionId": "TransactionId_1",
    "CustomerId": "CustomerId_1",
    "Amount": 1000.0,
    "Value": 1000,
    "TransactionStartTime": "2018-11-15T02:18:49Z",
    "FraudResult": 0,
}


def test_loads_rows_and_parses_timestamp(tmp_path):
    path = write_csv(tmp_path, [VALID_ROW, VALID_ROW])

    df = load_transactions(path)

    assert len(df) == 2
    assert pd.api.types.is_datetime64_any_dtype(df["TransactionStartTime"])


def test_missing_file_raises(tmp_path):
    with pytest.raises(FileNotFoundError):
        load_transactions(tmp_path / "does_not_exist.csv")


def test_missing_required_column_raises(tmp_path):
    row = {k: v for k, v in VALID_ROW.items() if k != "CustomerId"}
    path = write_csv(tmp_path, [row])

    with pytest.raises(ValueError, match="CustomerId"):
        load_transactions(path)
