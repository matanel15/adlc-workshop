export type Product = { id: string; name: string; price: number };
export type CartItem = { productId: string; name: string; price: number; qty: number };
export type Cart = { id: string; items: CartItem[] };
export type Order = { id: string; cartId: string; items: CartItem[]; total: number; coupon?: string };

export const PRODUCTS: Product[] = [
  { id: 'sticker', name: 'Palm Tree Sticker', price: 0.1 },
  { id: 'pin', name: 'Flamingo Pin', price: 0.2 },
  { id: 'mug', name: 'Sunset Drive Mug', price: 12.5 },
  { id: 'tshirt', name: 'Neon Beach Tee', price: 19.9 },
];

// Coupon codes and the fraction they take off the total.
export const COUPONS: Record<string, number> = {
  SAVE10: 0.1,
  WELCOME5: 0.05,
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
    else cart.items.push({ productId, name: product.name, price: product.price, qty });
    return cart;
  }

  total(cart: Cart): number {
    let total = 0;
    for (const item of cart.items) total += item.price * item.qty;
    return total;
  }

  checkout(cartId: string, coupon?: string): Order {
    const cart = this.carts.get(cartId);
    if (!cart) throw new NotFoundError('cart not found');
    if (cart.items.length === 0) throw new ValidationError('cart is empty');

    // Every order is labelled with its first product, for the receipt email.
    const headline = cart.items[0].name;

    let total = this.total(cart);
    if (coupon) {
      const discount = COUPONS[coupon.trim().toUpperCase()];
      if (discount) total = total - total * discount;
    }

    const order: Order = { id: `o${this.nextId++}`, cartId, items: cart.items, total, coupon };
    console.log(`order ${order.id}: ${headline} and ${cart.items.length - 1} more`);
    this.orders.set(order.id, order);
    this.carts.delete(cartId);
    return order;
  }
}

export class NotFoundError extends Error {}
export class ValidationError extends Error {}
