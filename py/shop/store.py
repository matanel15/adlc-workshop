"""In-memory shop: products, carts and orders.

Money is stored in integer cents everywhere. It becomes dollars only in the *_json helpers.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass, field

log = logging.getLogger("shop")


@dataclass
class Product:
    id: str
    name: str
    price_cents: int


@dataclass
class CartItem:
    productId: str
    name: str
    price_cents: int
    qty: int


@dataclass
class Cart:
    id: str
    items: list[CartItem] = field(default_factory=list)


@dataclass
class Order:
    id: str
    cartId: str
    items: list[CartItem]
    total_cents: int
    coupon: str | None = None


PRODUCTS = [
    Product("sticker", "Palm Tree Sticker", 10),
    Product("pin", "Flamingo Pin", 20),
    Product("mug", "Sunset Drive Mug", 1250),
    Product("tshirt", "Neon Beach Tee", 1990),
]

# Coupon codes (upper case) and the percent they take off the total.
COUPONS = {"SAVE10": 10, "WELCOME5": 5}


class NotFoundError(Exception):
    pass


class ValidationError(Exception):
    pass


class Shop:
    def __init__(self) -> None:
        self.carts: dict[str, Cart] = {}
        self.orders: dict[str, Order] = {}
        self._next_id = 1

    def _id(self, prefix: str) -> str:
        value = f"{prefix}{self._next_id}"
        self._next_id += 1
        return value

    def list_products(self) -> list[Product]:
        return PRODUCTS

    def create_cart(self) -> Cart:
        cart = Cart(id=self._id("c"))
        self.carts[cart.id] = cart
        return cart

    def get_order(self, order_id: str) -> Order:
        order = self.orders.get(order_id)
        if order is None:
            raise NotFoundError("order not found")
        return order

    def get_cart(self, cart_id: str) -> Cart | None:
        return self.carts.get(cart_id)

    def add_item(self, cart_id: str, product_id: str, qty: int) -> Cart:
        cart = self.carts.get(cart_id)
        if cart is None:
            raise NotFoundError("cart not found")
        product = next((p for p in PRODUCTS if p.id == product_id), None)
        if product is None:
            raise NotFoundError("product not found")
        if not isinstance(qty, int) or qty < 1:
            raise ValidationError("qty must be a positive integer")

        for item in cart.items:
            if item.productId == product_id:
                item.qty += qty
                return cart
        cart.items.append(CartItem(product_id, product.name, product.price_cents, qty))
        return cart

    def total_cents(self, cart: Cart) -> int:
        return sum(item.price_cents * item.qty for item in cart.items)

    def checkout(self, cart_id: str, coupon: str | None = None) -> Order:
        cart = self.carts.get(cart_id)
        if cart is None:
            raise NotFoundError("cart not found")
        if not cart.items:
            raise ValidationError("cart is empty")

        # Every order is labelled with its first product, for the receipt email.
        headline = cart.items[0].name

        total_cents = self.total_cents(cart)
        if coupon:
            percent = COUPONS.get(coupon.strip().upper())
            if percent:
                total_cents -= round(total_cents * percent / 100)

        order = Order(
            id=self._id("o"), cartId=cart_id, items=cart.items, total_cents=total_cents, coupon=coupon
        )
        log.info("order %s: %s and %d more", order.id, headline, len(cart.items) - 1)
        self.orders[order.id] = order
        del self.carts[cart_id]
        return order


def to_dollars(cents: int) -> float:
    return cents / 100


def _item_json(item: CartItem) -> dict:
    price = to_dollars(item.price_cents)
    return {"productId": item.productId, "name": item.name, "price": price, "qty": item.qty}


def product_json(product: Product) -> dict:
    return {"id": product.id, "name": product.name, "price": to_dollars(product.price_cents)}


def cart_json(cart: Cart, total_cents: int) -> dict:
    return {"id": cart.id, "items": [_item_json(i) for i in cart.items], "total": to_dollars(total_cents)}


def order_json(order: Order) -> dict:
    return {
        "id": order.id,
        "cartId": order.cartId,
        "items": [_item_json(i) for i in order.items],
        "total": to_dollars(order.total_cents),
        "coupon": order.coupon,
    }
