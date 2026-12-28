import pandas as pd

from services.monitoring import detect_spike


def test_baseline_excludes_the_day_being_tested():
    rows = []
    for day in range(20):
        high = 10 if day == 19 else day % 2
        for i in range(10):
            rows.append({
                "transaction_id": f"{day}-{i}",
                "timestamp": pd.Timestamp("2026-01-01", tz="UTC") + pd.Timedelta(days=day),
                "risk_level": "HIGH" if i < high else "LOW",
            })
    spike = detect_spike(pd.DataFrame(rows))
    assert spike["detected"]
    assert spike["expected_baseline"] <= 0.1
