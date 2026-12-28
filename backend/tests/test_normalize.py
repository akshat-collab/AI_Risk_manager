import pandas as pd
import pytest

from services.ml_pipeline import map_columns, normalize_dataset


def test_non_string_headers_do_not_crash():
    out = map_columns(pd.DataFrame({2024: [1], "Amt": [5]}))
    assert "amount" in out.columns


def test_new_device_flag_accepts_any_case():
    out = normalize_dataset(pd.DataFrame({"is_new_device": ["TRUE", "Yes", "False", 1.0]}))
    assert out["is_new_device"].tolist() == [1, 1, 0, 1]
