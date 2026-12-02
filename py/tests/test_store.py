import pytest

from shop.store import NotFoundError, Shop


def test_adds_items_and_totals_the_cart():
    shop = Shop()
    cart = shop.create_cart()
    shop.add_item(cart.id, "mug", 2)
    assert shop.total_cents(cart) == 2500


def test_merges_the_same_product_into_one_line():
    shop = Shop()
    cart = shop.create_cart()
    shop.add_item(cart.id, "mug", 1)
    shop.add_item(cart.id, "mug", 1)
    assert len(cart.items) == 1
    assert cart.items[0].qty == 2


def test_rejects_unknown_products():
    shop = Shop()
    cart = shop.create_cart()
    with pytest.raises(NotFoundError, match="product not found"):
        shop.add_item(cart.id, "nope", 1)


def test_adds_10_cents_and_20_cents_to_exactly_30_cents():
    shop = Shop()
    cart = shop.create_cart()
    shop.add_item(cart.id, "sticker", 1)
    shop.add_item(cart.id, "pin", 1)
    assert shop.total_cents(cart) == 30
