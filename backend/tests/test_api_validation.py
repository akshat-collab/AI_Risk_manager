def test_unknown_order_is_rejected(client):
    assert client.get("/api/transactions?order=sideways").status_code == 422


def test_unknown_sort_is_rejected(client):
    assert client.get("/api/transactions?sort=colour").status_code == 422


def test_risk_level_filter_is_validated(client):
    assert client.get("/api/transactions?risk_level=severe").status_code == 422
    assert client.get("/api/transactions?risk_level=high").status_code == 200


def test_malformed_date_is_rejected(client):
    assert client.get("/api/transactions?date_from=yesterday").status_code == 422
    assert client.get("/api/transactions?date_from=2020-01-01").json()["total"] > 0


def test_search_ignores_surrounding_spaces(client):
    assert client.get("/api/transactions", params={"q": "  TXN-100001  "}).json()["total"] == 1


def test_oversized_upload_is_rejected(client):
    big = b"a" * (10 * 1024 * 1024 + 2)
    res = client.post("/api/upload", files={"file": ("big.csv", big, "text/csv")})
    assert res.status_code == 400
    assert "10 MB" in res.json()["detail"]
