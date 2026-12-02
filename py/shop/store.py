"""In-memory shop: products, carts and orders."""

from __future__ import annotations

import logging
from dataclasses import asdict, dataclass, field

log = logging.getLogger("shop")


@dataclass
class Product:
    id: str
    name: str
    price: float


@dataclass
class CartItem:
    productId: str
    name: str
    price: float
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
    total: float
    coupon: str | None = None


PRODUCTS = [
    Product("sticker", "Palm Tree Sticker", 0.1),
    Product("pin", "Flamingo Pin", 0.2),
    Product("mug", "Sunset Drive Mug", 12.5),
    Product("tshirt", "Neon Beach Tee", 19.9),
]

# Coupon codes and the fraction they take off the total.
COUPONS = {"SAVE10": 0.1, "WELCOME5": 0.05}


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
        cart.items.append(CartItem(product_id, product.name, product.price, qty))
        return cart

    def total(self, cart: Cart) -> float:
        total = 0.0
        for item in cart.items:
            total += item.price * item.qty
        return total

    def checkout(self, cart_id: str, coupon: str | None = None) -> Order:
        cart = self.carts.get(cart_id)
        if cart is None:
            raise NotFoundError("cart not found")
        if not cart.items:
            raise ValidationError("cart is empty")

        # Every order is labelled with its first product, for the receipt email.
        headline = cart.items[0].name

        total = self.total(cart)
        if coupon:
            discount = COUPONS.get(coupon.strip().upper())
            if discount:
                total = total - total * discount

        order = Order(id=self._id("o"), cartId=cart_id, items=cart.items, total=total, coupon=coupon)
        log.info("order %s: %s and %d more", order.id, headline, len(cart.items) - 1)
        self.orders[order.id] = order
        del self.carts[cart_id]
        return order


def to_dict(obj) -> dict:
    return asdict(obj)
