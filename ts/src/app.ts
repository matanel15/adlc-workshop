import express, { type NextFunction, type Request, type Response } from 'express';
import path from 'node:path';
import { cartJson, NotFoundError, orderJson, productJson, Shop, ValidationError } from './shop.js';

export function createApp(shop = new Shop()) {
  const app = express();
  app.use(express.json());
  app.use(express.static(path.join(import.meta.dirname, '..', 'public')));

  app.get('/api/products', (_req, res) => {
    res.json(shop.listProducts().map(productJson));
  });

  app.post('/api/carts', (_req, res) => {
    res.status(201).json(cartJson(shop.createCart(), 0));
  });

  app.get('/api/carts/:id', (req, res) => {
    const cart = shop.getCart(req.params.id);
    if (!cart) return res.status(404).json({ error: 'cart not found' });
    res.json(cartJson(cart, shop.totalCents(cart)));
  });

  app.post('/api/carts/:id/items', (req, res) => {
    const { productId, qty = 1 } = req.body ?? {};
    const cart = shop.addItem(req.params.id, productId, qty);
    res.status(201).json(cartJson(cart, shop.totalCents(cart)));
  });

  app.post('/api/carts/:id/checkout', (req, res) => {
    const order = shop.checkout(req.params.id, req.body?.coupon);
    res.status(201).json(orderJson(order));
  });

  app.get('/api/orders/:id', (req, res) => {
    res.json(orderJson(shop.getOrder(req.params.id)));
  });

  app.use((err: Error, _req: Request, res: Response, _next: NextFunction) => {
    if (err instanceof NotFoundError) return res.status(404).json({ error: err.message });
    if (err instanceof ValidationError) return res.status(400).json({ error: err.message });
    console.error(err);
    res.status(500).json({ error: 'internal error' });
  });

  return app;
}
