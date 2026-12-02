# AGENTS.md

Tiny Shop: a small shop (products, carts, checkout, one web page) built twice for the ADLC workshop.
`ts/` and `py/` are independent copies of the same app. They must keep the same API and behaviour.

## Layout

- `ts/` TypeScript: Express (`src/app.ts` routes, `src/shop.ts` domain), Vitest in `tests/`, Playwright in `e2e/`.
- `py/` Python: FastAPI (`shop/app.py` routes, `shop/store.py` domain), pytest in `tests/`, Playwright in `e2e/`.
- `docs/API.md` the API reference for both stacks.
- Each stack serves the same page: `ts/public/index.html` and `py/shop/static/index.html`.

## Commands

| | TypeScript (run in `ts/`) | Python (run in `py/`) |
| --- | --- | --- |
| First setup | `npm run setup` | `make setup` |
| Run | `npm run dev` (port 3000) | `make dev` (port 8000) |
| Lint | `npm run lint` | `make lint` |
| Unit + API tests | `npm test` | `make test` |
| Browser tests | `npm run e2e` | `make e2e` |
| Everything | `npm run check` | `make check` |

## Rules

1. Money is stored and calculated in integer cents, never floats. Convert to dollars only at the API edge.
2. Run `check` for the stack you changed before you say a task is done. Done means green.
3. Never read, print or edit `.env` files. Ask the human if you need a value from one.
4. Freshness: when you change an endpoint or a command, update `docs/API.md` and this file in the same change.

## Harness

- Hooks (`scripts/hooks/`): `check` runs when the agent stops, and `.env` access is blocked.
  Wired up in `.claude/settings.json` and `.cursor/hooks.json`.
- Reviewer: the `evaluator` subagent (`.claude/agents/`, `.cursor/agents/`). Run it before committing.

## Conventions

- Domain errors are `NotFoundError` (404) and `ValidationError` (400). Never let an input cause a 500.
- Every bug fix starts with a failing test that reproduces it.
- Browser tests select elements only by `data-testid`.
