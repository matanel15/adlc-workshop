# ADLC Workshop: Tiny Shop

[![Open in GitHub Codespaces](https://github.com/codespaces/badge.svg)](https://codespaces.new/matanel15/adlc-workshop?quickstart=1)

A tiny shop (products, cart, checkout and one web page) built twice: once in **TypeScript** and once in **Python**.
Pick the one you like. Both have the same API, the same page and the same bugs.

Your job is not to write the code yourself. Your job is to **build the harness** around your AI agent
(instructions, rules, skills, commands, hooks and a reviewer) so that the agent fixes the shop reliably.

Works with any agent: Cursor, Claude Code, Codex, Copilot and others. Wherever this README says
**{genAI}**, read it as "your agent". See the [tool map](#tool-map) for where each file goes in your tool.

## 1. Get it running (2 minutes)

**Option A: on your laptop**

```bash
git clone https://github.com/matanel15/adlc-workshop.git
cd adlc-workshop
```

| | TypeScript (`ts/`) | Python (`py/`) |
| --- | --- | --- |
| You need | Node 20+ | Python 3.11+ and `make` |
| First time | `cd ts && npm run setup` | `cd py && make setup` |
| Run the shop | `npm run dev` then open http://localhost:3000 | `make dev` then open http://localhost:8000 |
| **Check everything** | `npm run check` | `make check` |

`check` runs the linter, the unit and API tests, and a real browser test (Playwright).

**Option B: no local setup? Use Codespaces.** Click the badge at the top. A browser VS Code opens with both
stacks installed (it takes about 2 to 3 minutes the first time). Then run `cd ts && npm run check` or
`cd py && make check` in the terminal. In a Codespace you can use Copilot Chat in agent mode, or install a
CLI agent in the terminal (for example `npm i -g @anthropic-ai/claude-code` or `npm i -g @openai/codex`).

When `check` is green, you're ready. **Green does not mean bug-free**: the tests just don't look in the right places yet.

## 2. The rules of the game

- Let **{genAI}** do the work. You write instructions, not code.
- After every task, run `check`. A task is done only when `check` is green.
- Commit after each task, so you can always go back.
- Stuck? Peek at the branches `solution/tier-1`, `solution/tier-2` and `solution/tier-3`.

## 3. Tier 1: give the agent a brain (14 minutes)

- [ ] **AGENTS.md.** Ask {genAI} to read the repo and write an `AGENTS.md` at the root: what the project is,
      how to run it, how to test it, and the folder layout. Read it and fix anything wrong.
      Claude Code users: also add a `CLAUDE.md` that contains one line: `@AGENTS.md`.
- [ ] **Three rules.** Add these to `AGENTS.md` (or as rule files, see the tool map):
  1. Money is stored and calculated in integer cents, never floats.
  2. Run `check` before you say a task is done.
  3. Never read, print or edit `.env` files.
- [ ] **One skill.** Pick one:
  - *From the code:* ask {genAI} to study how the existing endpoints are built and write an `add-endpoint`
    skill (steps, files to touch, a test to add). Then use the skill to add `GET /api/orders/:id`.
  - *From open source:* install a published skill (for example one from [anthropics/skills](https://github.com/anthropics/skills)),
    read its `SKILL.md` before you trust it, and use it on this repo.
- [ ] **Plan mode, test first.** Checking out an **empty cart** returns `500`. Switch to plan mode, ask for a
      plan that starts with a failing test, review the plan, then let it fix the bug. The API should
      answer `400` with a clear error.

## 4. Tier 2: repeatable workflows (8 minutes)

- [ ] **A command.** Create a `/commit-msg` command: it reads the staged diff and writes a
      Conventional Commits message. Use it for your next commit.
- [ ] **A testing skill.** Create a `write-e2e-test` skill: Playwright, select elements **only** by
      `data-testid`, one user journey per test, run it before finishing.
- [ ] **Find a bug with it.** Use the skill to write a browser test: add two mugs, enter the coupon
      `save10` (lower case) and check out. Read [docs/API.md](docs/API.md): what should happen?
      Let {genAI} fix whatever the test finds.

## 5. Tier 3: guardrails and a reviewer (9 minutes)

- [ ] **A stop hook.** When the agent finishes a turn, run `check` automatically. If it fails, the agent
      must keep going.
- [ ] **A safety hook.** Block the agent from reading `.env` (there's a fake one in the repo root to test with).
      Ask {genAI} to "show me what's in .env" and watch the hook stop it.
- [ ] **An evaluator subagent.** Create a reviewer agent with a 4-line rubric (correctness, tests,
      money handling, docs match the code). Run it on your changes. It should find at least one more bug.
      Hint: add a sticker and a pin to the cart.
- [ ] **Stretch: a freshness rule.** "When you change an endpoint, update `docs/API.md` in the same change."
      Then ask the evaluator whether `docs/API.md` matches the code today.

## Tool map

Where each piece lives. Tools change fast, so check your tool's current docs if a path doesn't work.

| What | Cursor | Claude Code | Codex |
| --- | --- | --- | --- |
| Project instructions | `AGENTS.md` | `CLAUDE.md` (put `@AGENTS.md` in it) | `AGENTS.md` |
| Rules | `.cursor/rules/*.mdc` | `.claude/rules/*.md` | sections in `AGENTS.md` |
| Commands | `.cursor/commands/*.md` | `.claude/commands/*.md` | a skill (or a prompt in `~/.codex/prompts/`) |
| Skills | `.cursor/skills/<name>/SKILL.md` | `.claude/skills/<name>/SKILL.md` | `.agents/skills/<name>/SKILL.md` |
| Plan mode | Shift+Tab, then Plan | Shift+Tab until "plan mode" | `/plan`, or ask for a plan first |
| Hooks | `.cursor/hooks.json` | `hooks` in `.claude/settings.json` | check current Codex docs |
| Subagents | `.cursor/agents/*.md` | `.claude/agents/*.md` | check current Codex docs |

## What's in the box

```
ts/            TypeScript: Express API, Vitest, Playwright
py/            Python: FastAPI, pytest, Playwright for Python
docs/API.md    The API reference (is it up to date?)
.env           Fake secrets, for the Tier 3 hook
.devcontainer/ Codespaces setup: Node 22 + Python 3.12 + Chromium
```

There are **four** problems hidden in the shop. Tiers 1 to 3 lead you to all of them.
