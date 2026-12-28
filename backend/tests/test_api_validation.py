def test_unknown_order_is_rejected(client):
    assert client.get("/api/transactions?order=sideways").status_code == 422


def test_unknown_sort_is_rejected(client):
    assert client.get("/api/transactions?sort=colour").status_code == 422


def test_risk_level_filter_is_validated(client):
    assert client.get("/api/transactions?risk_level=severe").status_code == 422
    assert client.get("/api/transactions?risk_level=high").status_code == 200
