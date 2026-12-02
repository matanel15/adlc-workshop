# Tiny Shop, Python version. Run `make help` to list targets.
VENV := .venv
PY := $(VENV)/bin/python

.PHONY: help setup dev lint test e2e check

help:
	@echo "make setup  install deps + browser (first time)"
	@echo "make dev    run the shop on http://localhost:8000"
	@echo "make check  lint + unit/API tests + browser tests"

setup:
	python3 -m venv $(VENV)
	$(PY) -m pip install -q --upgrade pip
	$(PY) -m pip install -q -e ".[dev]"
	$(PY) -m playwright install chromium

dev:
	$(PY) -m uvicorn shop.app:app --reload --port 8000

lint:
	$(PY) -m ruff check .

test:
	$(PY) -m pytest -q tests

e2e:
	$(PY) -m pytest -q e2e

check: lint test e2e
