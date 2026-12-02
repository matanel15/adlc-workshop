---
name: write-e2e-test
description: Write a Playwright browser test for Tiny Shop (TypeScript or Python). Use when asked for an E2E, browser or UI test, or to reproduce a bug a user would see on the page.
---

# Write an E2E test

## Where tests go

- TypeScript: `ts/e2e/*.spec.ts` using `@playwright/test`. Run with `npm run e2e` in `ts/`.
- Python: `py/e2e/test_*.py` using the `page` and `base_url` fixtures. Run with `make e2e` in `py/`.

## Rules

1. **Select elements only by `data-testid`**: `page.getByTestId('checkout-button')` / `page.get_by_test_id("checkout-button")`.
   No CSS classes, no text selectors, no XPath. If an element has no `data-testid`, add one to the page
   (`ts/public/index.html` and `py/shop/static/index.html`, keep both in sync).
2. **One user journey per test**, named after what the user does: `a shopper can use a lower-case coupon`.
3. **Assert what the user sees**, with auto-waiting assertions (`expect(locator).toHaveText(...)`).
   Never use fixed sleeps.
4. Write the test so it **fails for the bug** first. Run it and confirm the failure message makes sense.
5. Then fix the code, run the test again, then run the whole `check`.

## Useful test ids

`add-<productId>` (sticker, pin, mug, tshirt), `cart-total`, `cart-items`, `coupon-input`, `checkout-button`, `message`.

## Template (TypeScript)

```ts
import { expect, test } from '@playwright/test';

test('a shopper can ...', async ({ page }) => {
  await page.goto('/');
  await page.getByTestId('add-mug').click();
  await expect(page.getByTestId('cart-total')).toHaveText('12.5');
});
```
