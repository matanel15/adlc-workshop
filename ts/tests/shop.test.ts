import { describe, expect, it } from 'vitest';
import { Shop } from '../src/shop.js';

describe('Shop', () => {
  it('adds items and totals the cart', () => {
    const shop = new Shop();
    const cart = shop.createCart();
    shop.addItem(cart.id, 'mug', 2);
    expect(shop.totalCents(cart)).toBe(2500);
  });

  it('merges the same product into one line', () => {
    const shop = new Shop();
    const cart = shop.createCart();
    shop.addItem(cart.id, 'mug', 1);
    shop.addItem(cart.id, 'mug', 1);
    expect(cart.items).toHaveLength(1);
    expect(cart.items[0].qty).toBe(2);
  });

  it('rejects unknown products', () => {
    const shop = new Shop();
    const cart = shop.createCart();
    expect(() => shop.addItem(cart.id, 'nope', 1)).toThrow('product not found');
  });

  it('adds 10 cents and 20 cents to exactly 30 cents', () => {
    const shop = new Shop();
    const cart = shop.createCart();
    shop.addItem(cart.id, 'sticker', 1);
    shop.addItem(cart.id, 'pin', 1);
    expect(shop.totalCents(cart)).toBe(30);
  });
});
