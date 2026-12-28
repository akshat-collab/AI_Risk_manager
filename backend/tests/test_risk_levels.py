import pytest

from services.ml_pipeline import recommendation, risk_level


@pytest.mark.parametrize("score,level", [(0, "LOW"), (24.9, "LOW"), (25, "MEDIUM"), (50, "HIGH"), (75, "CRITICAL")])
def test_risk_level_boundaries(score, level):
    assert risk_level(score) == level
    assert recommendation(level)
