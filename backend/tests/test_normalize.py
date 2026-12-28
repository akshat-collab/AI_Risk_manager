import pandas as pd
import pytest

from services.ml_pipeline import map_columns, normalize_dataset


def test_non_string_headers_do_not_crash():
    out = map_columns(pd.DataFrame({2024: [1], "Amt": [5]}))
    assert "amount" in out.columns


def test_new_device_flag_accepts_any_case():
    out = normalize_dataset(pd.DataFrame({"is_new_device": ["TRUE", "Yes", "False", 1.0]}))
    assert out["is_new_device"].tolist() == [1, 1, 0, 1]


def test_categories_match_prediction_casing():
    out = normalize_dataset(pd.DataFrame({"device_type": [" Mobile ", None], "location": ["us-ca", "IN-del"]}))
    assert out["device_type"].iloc[0] == "mobile"
    assert pd.isna(out["device_type"].iloc[1])
    assert out["location"].tolist() == ["US-CA", "IN-DEL"]


def test_text_in_numeric_column_becomes_missing():
    out = normalize_dataset(pd.DataFrame({"amount": ["12.5", "n/a"]}))
    assert out["amount"].iloc[0] == 12.5
    assert pd.isna(out["amount"].iloc[1])
