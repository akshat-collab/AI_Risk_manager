PAYLOAD = {
    "amount": 420, "hour": 14, "customer_age": 34, "account_age_days": 420, "num_transactions": 28,
    "previous_chargebacks": 0, "previous_returns": 1, "device_type": "mobile",
    "payment_method": "credit_card", "location": "US-CA", "transaction_frequency": 3.2,
    "failed_payment_attempts": 0,
}


def test_predict_returns_score_and_reasons(client):
    body = client.post("/api/predict", json=PAYLOAD).json()
    assert 0 <= body["risk_score"] <= 100
    assert body["explanations"]


def test_predict_rejects_unknown_location(client):
    assert client.post("/api/predict", json={**PAYLOAD, "location": "MARS"}).status_code == 422
