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


def test_rejects_checkout_of_an_empty_cart_with_400():
    client = TestClient(create_app())
    cart = client.post("/api/carts").json()
    res = client.post(f"/api/carts/{cart['id']}/checkout", json={})
    assert res.status_code == 400
    assert res.json()["error"] == "cart is empty"


def test_gets_an_order_by_id():
    client = TestClient(create_app())
    cart = client.post("/api/carts").json()
    client.post(f"/api/carts/{cart['id']}/items", json={"productId": "mug", "qty": 1})
    order = client.post(f"/api/carts/{cart['id']}/checkout", json={}).json()
    res = client.get(f"/api/orders/{order['id']}")
    assert res.status_code == 200
    assert res.json() == order


def test_returns_404_for_an_unknown_order():
    res = TestClient(create_app()).get("/api/orders/nope")
    assert res.status_code == 404
    assert res.json()["error"] == "order not found"


def test_returns_a_sticker_plus_a_pin_as_exactly_0_3():
    client = TestClient(create_app())
    cart = client.post("/api/carts").json()
    client.post(f"/api/carts/{cart['id']}/items", json={"productId": "sticker", "qty": 1})
    res = client.post(f"/api/carts/{cart['id']}/items", json={"productId": "pin", "qty": 1})
    assert res.json()["total"] == 0.3
