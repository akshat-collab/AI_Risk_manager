import pandas as pd
import pytest

from services.ml_pipeline import map_columns, normalize_dataset


def test_non_string_headers_do_not_crash():
    out = map_columns(pd.DataFrame({2024: [1], "Amt": [5]}))
    assert "amount" in out.columns
