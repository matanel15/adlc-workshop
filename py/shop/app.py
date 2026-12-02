"""FastAPI app for Tiny Shop."""

from __future__ import annotations

from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import FileResponse, JSONResponse
from pydantic import BaseModel

from shop.store import NotFoundError, Shop, ValidationError, cart_json, order_json, product_json

STATIC = Path(__file__).parent / "static"


class AddItem(BaseModel):
    productId: str
    qty: int = 1


class CheckoutBody(BaseModel):
    coupon: str | None = None


def create_app(shop: Shop | None = None) -> FastAPI:
    shop = shop or Shop()
    app = FastAPI(title="Tiny Shop")

    @app.exception_handler(NotFoundError)
    async def not_found(_req: Request, exc: NotFoundError) -> JSONResponse:
        return JSONResponse({"error": str(exc)}, status_code=404)

    @app.exception_handler(ValidationError)
    async def invalid(_req: Request, exc: ValidationError) -> JSONResponse:
        return JSONResponse({"error": str(exc)}, status_code=400)

    @app.get("/")
    def index() -> FileResponse:
        return FileResponse(STATIC / "index.html")

    @app.get("/api/products")
    def products() -> list[dict]:
        return [product_json(p) for p in shop.list_products()]

    @app.post("/api/carts", status_code=201)
    def create_cart() -> dict:
        return cart_json(shop.create_cart(), 0)

    @app.get("/api/carts/{cart_id}")
    def get_cart(cart_id: str):
        cart = shop.get_cart(cart_id)
        if cart is None:
            return JSONResponse({"error": "cart not found"}, status_code=404)
        return cart_json(cart, shop.total_cents(cart))

    @app.post("/api/carts/{cart_id}/items", status_code=201)
    def add_item(cart_id: str, body: AddItem) -> dict:
        cart = shop.add_item(cart_id, body.productId, body.qty)
        return cart_json(cart, shop.total_cents(cart))

    @app.post("/api/carts/{cart_id}/checkout", status_code=201)
    def checkout(cart_id: str, body: CheckoutBody | None = None) -> dict:
        order = shop.checkout(cart_id, body.coupon if body else None)
        return order_json(order)

    @app.get("/api/orders/{order_id}")
    def get_order(order_id: str) -> dict:
        return order_json(shop.get_order(order_id))

    return app


app = create_app()
