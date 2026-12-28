def test_unknown_order_is_rejected(client):
    assert client.get("/api/transactions?order=sideways").status_code == 422


def test_unknown_sort_is_rejected(client):
    assert client.get("/api/transactions?sort=colour").status_code == 422
