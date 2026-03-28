SHELL := /bin/zsh

.PHONY: install infra-up infra-down migrate seed dev api web workers test lint typecheck format

install:
	pnpm install
	uv sync

infra-up:
	docker compose up -d postgres redis clickhouse minio

infra-down:
	docker compose down

migrate:
	uv run python -m scripts.migrate

seed:
	uv run python -m scripts.seed_demo

api:
	uv run uvicorn apps.api.app.main:app --reload --host 0.0.0.0 --port 8000

web:
	pnpm --filter @trendlens/admin-web dev

workers:
	uv run python -m scripts.run_workers

dev:
	@echo "Start infra with 'make infra-up', then run 'make api', 'make workers', and 'make web' in separate terminals."

test:
	uv run pytest
	pnpm -r test

lint:
	uv run ruff check .
	pnpm -r lint

typecheck:
	uv run pyright
	pnpm -r typecheck

format:
	uv run ruff format .
