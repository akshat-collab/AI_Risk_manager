import pytest

from services.state import AppState
from services.synthetic_data import generate_synthetic_transactions


@pytest.mark.parametrize("labels,message", [("maybe", "only 0 or 1"), (0, "at least 10")])
def test_bad_labels_give_clear_errors(labels, message):
    df = generate_synthetic_transactions(n=300, inject_spike=False)
    df["is_fraud"] = labels
    with pytest.raises(ValueError, match=message):
        AppState().fit_dataframe(df, is_demo=False, dataset_name="x")
