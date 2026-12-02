// Money is stored in integer cents everywhere. It becomes dollars only in the *Json helpers below.
export type Product = { id: string; name: string; priceCents: number };
export type CartItem = { productId: string; name: string; priceCents: number; qty: number };
export type Cart = { id: string; items: CartItem[] };
export type Order = { id: string; cartId: string; items: CartItem[]; totalCents: number; coupon?: string };

export const PRODUCTS: Product[] = [
  { id: 'sticker', name: 'Palm Tree Sticker', priceCents: 10 },
  { id: 'pin', name: 'Flamingo Pin', priceCents: 20 },
  { id: 'mug', name: 'Sunset Drive Mug', priceCents: 1250 },
  { id: 'tshirt', name: 'Neon Beach Tee', priceCents: 1990 },
];

// Coupon codes (upper case) and the percent they take off the total.
export const COUPONS: Record<string, number> = {
  SAVE10: 10,
  WELCOME5: 5,
};

export class Shop {
  private carts = new Map<string, Cart>();
  private orders = new Map<string, Order>();
  private nextId = 1;

  listProducts(): Product[] {
    return PRODUCTS;
  }

  createCart(): Cart {
    const cart: Cart = { id: `c${this.nextId++}`, items: [] };
    this.carts.set(cart.id, cart);
    return cart;
  }

  getOrder(id: string): Order {
    const order = this.orders.get(id);
    if (!order) throw new NotFoundError('order not found');
    return order;
  }

  getCart(id: string): Cart | undefined {
    return this.carts.get(id);
  }

  addItem(cartId: string, productId: string, qty: number): Cart {
    const cart = this.carts.get(cartId);
    if (!cart) throw new NotFoundError('cart not found');
    const product = PRODUCTS.find((p) => p.id === productId);
    if (!product) throw new NotFoundError('product not found');
    if (!Number.isInteger(qty) || qty < 1) throw new ValidationError('qty must be a positive integer');

    const existing = cart.items.find((i) => i.productId === productId);
    if (existing) existing.qty += qty;
    else cart.items.push({ productId, name: product.name, priceCents: product.priceCents, qty });
    return cart;
  }

  totalCents(cart: Cart): number {
    let total = 0;
    for (const item of cart.items) total += item.priceCents * item.qty;
    return total;
  }

  checkout(cartId: string, coupon?: string): Order {
    const cart = this.carts.get(cartId);
    if (!cart) throw new NotFoundError('cart not found');
    if (cart.items.length === 0) throw new ValidationError('cart is empty');

    // Every order is labelled with its first product, for the receipt email.
    const headline = cart.items[0].name;

    let totalCents = this.totalCents(cart);
    if (coupon) {
      const percent = COUPONS[coupon.trim().toUpperCase()];
      if (percent) totalCents -= Math.round((totalCents * percent) / 100);
    }

    const order: Order = { id: `o${this.nextId++}`, cartId, items: cart.items, totalCents, coupon };
    console.log(`order ${order.id}: ${headline} and ${cart.items.length - 1} more`);
    this.orders.set(order.id, order);
    this.carts.delete(cartId);
    return order;
  }
}

export const toDollars = (cents: number) => cents / 100;

const itemJson = ({ priceCents, ...rest }: CartItem) => ({ ...rest, price: toDollars(priceCents) });

export const productJson = ({ priceCents, ...rest }: Product) => ({ ...rest, price: toDollars(priceCents) });

export const cartJson = (cart: Cart, totalCents: number) => ({
  id: cart.id,
  items: cart.items.map(itemJson),
  total: toDollars(totalCents),
});

export const orderJson = ({ totalCents, items, ...rest }: Order) => ({
  ...rest,
  items: items.map(itemJson),
  total: toDollars(totalCents),
});

export class NotFoundError extends Error {}
export class ValidationError extends Error {}
