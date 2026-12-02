---
paths:
  - "ts/src/**"
  - "py/shop/**"
---

# Money handling

- Store and calculate money in integer cents (`priceCents`, `totalCents`). Never use floats for money.
- Round only once, when converting cents to dollars for the API response.
- Percentage discounts: `Math.round(totalCents * percent / 100)` in TS, `round(total_cents * percent / 100)` in Python.
