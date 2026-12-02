import { expect, test } from '@playwright/test';

test('a shopper can add a product and check out', async ({ page }) => {
  await page.goto('/');
  await page.getByTestId('add-mug').click();
  await expect(page.getByTestId('cart-total')).toHaveText('12.5');
  await page.getByTestId('checkout-button').click();
  await expect(page.getByTestId('message')).toContainText('Paid 12.5');
});

test('a shopper can use a lower-case coupon', async ({ page }) => {
  await page.goto('/');
  await page.getByTestId('add-mug').click();
  await page.getByTestId('add-mug').click();
  await expect(page.getByTestId('cart-total')).toHaveText('25');
  await page.getByTestId('coupon-input').fill('save10');
  await page.getByTestId('checkout-button').click();
  await expect(page.getByTestId('message')).toContainText('Paid 22.5');
});
