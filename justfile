# BillSaathi task runner. Install `just` (https://github.com/casey/just), then run `just` to list tasks.
# Works on Windows, macOS and Linux.

set dotenv-load := true
set windows-shell := ["powershell.exe", "-NoLogo", "-NoProfile", "-Command"]

# List all tasks
default:
    @just --list

# Install API and web dependencies
install:
    cd api; uv sync
    cd web; pnpm install --frozen-lockfile

# Run the FastAPI back end on http://localhost:8000 (auto-reload)
[working-directory: 'api']
dev-api:
    uv run uvicorn app.main:app --reload --port 8000

# Run the Next.js front end on http://localhost:3000
[working-directory: 'web']
dev-web:
    pnpm dev

# Start local Postgres (pgvector) in Docker and wait until it is healthy
db-up:
    docker compose up -d --wait db

# Stop local Postgres (data is kept in the named volume)
db-down:
    docker compose down

# Run all tests (API + web)
test: test-api test-web

[working-directory: 'api']
test-api:
    uv run pytest

[working-directory: 'web']
test-web:
    pnpm test

# Lint, format-check and typecheck everything
lint: lint-api lint-web

[working-directory: 'api']
lint-api:
    uv run ruff check .
    uv run ruff format --check .
    uv run mypy app tests

[working-directory: 'web']
lint-web:
    pnpm lint
    pnpm typecheck

# Auto-fix formatting and simple lint issues in the API
[working-directory: 'api']
fmt:
    uv run ruff format .
    uv run ruff check --fix .

# Everything CI runs
check: lint test
