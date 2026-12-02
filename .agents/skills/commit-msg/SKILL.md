---
name: commit-msg
description: Write a Conventional Commits message for the staged changes. Use when the user asks for a commit message or to commit.
---

Write a commit message for the **staged** changes.

1. Run `git diff --staged`. If nothing is staged, say so and stop.
2. Pick the type: `feat`, `fix`, `test`, `docs`, `refactor` or `chore`. Add a scope when one area changed: `ts`, `py`, `docs`, `harness`.
3. Subject line: `type(scope): summary`, imperative, at most 60 characters, no full stop.
4. Body (only if the change is not obvious): what changed and why, wrapped at 72 characters.
   If a test was added for a bug, name the bug.
5. Show the message in a code block and ask before running `git commit`.
