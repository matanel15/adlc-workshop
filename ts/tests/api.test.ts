import request from 'supertest';
import { describe, expect, it } from 'vitest';
import { createApp } from '../src/app.js';

describe('API', () => {
  it('lists products', async () => {
    const res = await request(createApp()).get('/api/products');
    expect(res.status).toBe(200);
    expect(res.body.length).toBeGreaterThan(0);
  });

  it('checks out a cart', async () => {
    const app = createApp();
    const cart = await request(app).post('/api/carts');
    await request(app).post(`/api/carts/${cart.body.id}/items`).send({ productId: 'tshirt', qty: 1 });
    const order = await request(app).post(`/api/carts/${cart.body.id}/checkout`).send({});
    expect(order.status).toBe(201);
    expect(order.body.total).toBe(19.9);
  });

  it('rejects checkout of an empty cart with 400', async () => {
    const app = createApp();
    const cart = await request(app).post('/api/carts');
    const res = await request(app).post(`/api/carts/${cart.body.id}/checkout`).send({});
    expect(res.status).toBe(400);
    expect(res.body.error).toBe('cart is empty');
  });

  it('gets an order by id', async () => {
    const app = createApp();
    const cart = await request(app).post('/api/carts');
    await request(app).post(`/api/carts/${cart.body.id}/items`).send({ productId: 'mug', qty: 1 });
    const order = await request(app).post(`/api/carts/${cart.body.id}/checkout`).send({});
    const res = await request(app).get(`/api/orders/${order.body.id}`);
    expect(res.status).toBe(200);
    expect(res.body).toEqual(order.body);
  });

  it('returns 404 for an unknown order', async () => {
    const res = await request(createApp()).get('/api/orders/nope');
    expect(res.status).toBe(404);
    expect(res.body.error).toBe('order not found');
  });

  it('returns a sticker plus a pin as exactly 0.3', async () => {
    const app = createApp();
    const cart = await request(app).post('/api/carts');
    await request(app).post(`/api/carts/${cart.body.id}/items`).send({ productId: 'sticker', qty: 1 });
    const res = await request(app).post(`/api/carts/${cart.body.id}/items`).send({ productId: 'pin', qty: 1 });
    expect(res.body.total).toBe(0.3);
  });
});
