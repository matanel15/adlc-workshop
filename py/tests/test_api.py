from fastapi.testclient import TestClient

from shop.app import create_app


def test_lists_products():
    client = TestClient(create_app())
    res = client.get("/api/products")
    assert res.status_code == 200
    assert len(res.json()) > 0


def test_checks_out_a_cart():
    client = TestClient(create_app())
    cart = client.post("/api/carts").json()
    client.post(f"/api/carts/{cart['id']}/items", json={"productId": "tshirt", "qty": 1})
    order = client.post(f"/api/carts/{cart['id']}/checkout", json={})
    assert order.status_code == 201
    assert order.json()["total"] == 19.9
