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
});
