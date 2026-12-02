#!/usr/bin/env bash
# Runs once when the Codespace (or local dev container) is created.
set -euo pipefail
cd "$(dirname "$0")/.."

echo "==> TypeScript stack"
(cd ts && npm ci && npx playwright install --with-deps chromium)

echo "==> Python stack"
(cd py && make setup)

echo
echo "Ready. Try:  cd ts && npm run check    or    cd py && make check"
