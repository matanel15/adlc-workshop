---
name: add-endpoint
description: Add a new HTTP endpoint to Tiny Shop in both stacks (ts/ and py/), with tests and docs. Use when asked to add or change an API route.
---

# Add an endpoint

Tiny Shop has two stacks that must stay identical. Do every step for **both** `ts/` and `py/`
unless the human says only one.

1. **Domain first.** Add the behaviour to the domain class: `ts/src/shop.ts` (`Shop`) and `py/shop/store.py` (`Shop`).
   Raise `NotFoundError` for missing things and `ValidationError` for bad input. Never return `null` to the route.
2. **Failing test.** Add an API test before the route exists:
   - TS: `ts/tests/api.test.ts`, using `supertest` against `createApp()`.
   - Python: `py/tests/test_api.py`, using `TestClient(create_app())`.
   Cover the happy path and the 404 path. Run it and see it fail.
3. **Route.** Add the route next to the related routes: `ts/src/app.ts` and `py/shop/app.py`.
   Keep the same path, status codes and JSON field names in both stacks (camelCase fields).
4. **Docs.** Add a row to the table in `docs/API.md`.
5. **Check.** Run `npm run check` in `ts/` and `make check` in `py/`. Both must be green.

## Example

`GET /api/orders/:id` returns the order JSON from checkout, or `404 {"error": "order not found"}`.
