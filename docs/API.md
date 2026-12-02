# Tiny Shop API

Both stacks (`ts/` and `py/`) serve the same API.

| Method | Path | What it does |
| --- | --- | --- |
| GET | `/api/products` | List products |
| POST | `/api/carts` | Create an empty cart |
| GET | `/api/carts/:id` | Get a cart and its total |
| POST | `/api/carts/:id/items` | Add `{ productId, qty }` to a cart |
| POST | `/api/carts/:id/checkout` | Check out, optional `{ coupon }`. Empty cart: `400` |
| GET | `/api/orders/:id` | Get an order |

## Coupons

Coupon codes are case-insensitive. `SAVE10` takes 10% off, `WELCOME5` takes 5% off.

## Money

The shop stores money in integer cents. The API returns prices and totals in dollars (for example `12.5`).
