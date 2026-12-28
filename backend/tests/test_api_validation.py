def test_unknown_order_is_rejected(client):
    assert client.get("/api/transactions?order=sideways").status_code == 422
