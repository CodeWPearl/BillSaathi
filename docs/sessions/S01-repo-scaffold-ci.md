# S01 — Repo scaffold and CI

**Goal:** a clean monorepo with a running FastAPI app, a running Next.js app, local Postgres, and CI that fails on broken code.
**Prerequisites:** S00 done.

## Part 1.1 — Monorepo structure

```
Read CLAUDE.md. Create the repository layout exactly as described in CLAUDE.md. Initialise git with main as the default branch. Add a root .gitignore covering Python, Node, .env files, ML artifacts larger than 5 MB, .DS_Store and IDE folders. Add .env.example listing every environment variable from docs/sessions/S00-accounts-keys-tools.md part 0.2 plus DATABASE_URL for local Postgres, LLM_PROVIDER, JOBS_SECRET, AUTH_SECRET, STAFF_PASSWORD, MANAGER_PASSWORD, EMAIL_FROM, API_BASE_URL, CORS_ORIGINS, DATABASE_URL_DIRECT, GEMINI_MODEL, GEMINI_EMBED_MODEL, MISTRAL_MODEL, OLLAMA_MODEL, LLM_DAILY_BUDGET, TURNSTILE_SITE_KEY, TURNSTILE_SECRET_KEY, SENTRY_DSN (optional), DEMO_RESET_ENABLED, APP_TIMEZONE (Asia/Kolkata), each with a one-line comment and no values. Add a root README.md stub with the project one-liner and the disclaimer "Independent prototype. Not affiliated with CESC. Synthetic data."
```

## Part 1.2 — FastAPI back end skeleton

```
Inside api/, set up a Python 3.12 project with uv. Dependencies: fastapi, uvicorn, pydantic v2, pydantic-settings, sqlmodel, alembic, psycopg[binary], pgvector, httpx, pyyaml, pandas, numpy, scikit-learn, lightgbm, joblib, python-multipart. Put PDF tools (pypdf, pdfplumber) in a separate "ingest" dependency group used only by data/knowledge, not by the API runtime. Dev dependencies: pytest, pytest-asyncio, ruff, mypy. Create app/main.py with a FastAPI app, CORS limited to localhost:3000 and the future Vercel domain from an env variable, a /api/health endpoint returning status and version, and a config module using pydantic-settings that reads all variables from .env.example. Add a test for /api/health. Add ruff and mypy config to pyproject.toml. Show me how to run it locally.
```

## Part 1.3 — Local Postgres with Docker

```
Create docker-compose.yml at the repo root with the pgvector/pgvector:pg16 image (PostgreSQL 16 with pgvector; named volume, port 5432, credentials from .env), an init script that runs CREATE EXTENSION IF NOT EXISTS vector, and an optional Adminer service on port 8080. Update .env.example with the local DATABASE_URL format. Add a /api/health/db endpoint that runs SELECT 1 and a test that is skipped when no database is available.
```

## Part 1.4 — Next.js front end skeleton

```
Inside web/, create a Next.js app with the App Router, TypeScript, Tailwind CSS, ESLint and pnpm. Install shadcn/ui (init only, no components yet), TanStack Query, Recharts, Framer Motion, Lucide icons and zod. Add next.config rewrites so that /api/:path* is proxied to the URL in the API_BASE_URL env variable (default http://localhost:8000). Create a typed API client in web/lib/api.ts that calls /api/health. Replace the default home page with a plain placeholder that shows the health status. Do not design anything yet; design starts in S10. Add scripts: dev, build, lint, typecheck.
```

## Part 1.5 — CI pipeline

```
Create .github/workflows/ci.yml that runs on every push and pull request: (1) api job: set up uv and Python 3.12, start a pgvector/pgvector:pg16 service container, run ruff, mypy and pytest; (2) web job: set up pnpm and Node 20, run lint, typecheck and build. Cache dependencies. Make the workflow fail on any error. Then add a Makefile or justfile at the root with commands: dev-api, dev-web, db-up, db-down, test, lint.
```

## Part 1.6 — First push

```
Run all tests and checks locally. Commit with "chore: scaffold monorepo with FastAPI, Next.js, Postgres and CI". Show me the exact commands to add the GitHub remote and push, but do not push yourself.
```

## Part 1.8 — Production basics

```
Read the "Free-tier production rules" in CLAUDE.md. In api/: make the database engine use NullPool and read DATABASE_URL (pooled) for the app and DATABASE_URL_DIRECT for Alembic; store all timestamps as UTC (timezone-aware) and add a helper that formats times in APP_TIMEZONE; read every model name from settings; add structured JSON logging with a request ID middleware; add optional Sentry setup that only activates when SENTRY_DSN is set. Add tests for the time helper and settings.
```

## Part 1.9 — Language setup

```
In web/, set up next-intl with locales bn, hi and en (default bn for consumer pages, en for staff pages, switchable), message files in web/messages/, and Bengali-capable fonts loaded through next/font. Add a test script that fails if any key exists in one locale file but not the others. Move the placeholder page text into the message files.
```

## Part 1.10 — Walking-skeleton deployment (week 1)

```
Deploy a minimal version now so platform problems appear in week 1, not week 6. Give me step-by-step instructions to: create the Supabase project (region Mumbai), turn off the Data API, enable the vector extension, and note the Postgres version so local Docker and CI can match it; create two Vercel projects from this public GitHub repo (root api/ and root web/) with the environment variables they need; deploy; and confirm that production /api/health, /api/health/db and the web page (through the /api rewrite) all work. Do not deploy yourself; walk me through it and verify with curl afterwards.
```

## Part 1.11 — ML runtime check on Vercel

```
Create a tiny throwaway endpoint /api/health/ml that lazily imports LightGBM and scikit-learn, trains nothing, loads a 100 KB dummy model saved with joblib, and returns one prediction plus the import time. Deploy it and report: does it load, bundle size, cold-start time. If LightGBM fails to load on Vercel, switch the project to scikit-learn HistGradientBoosting, record the decision in docs/decisions.md, and update CLAUDE.md's stack table. Keep the endpoint (it becomes part of the health checks).
```

## Acceptance checklist

- [x] `make dev-api` (`just dev-api`) serves `/api/health`
- [x] `make dev-web` (`just dev-web`) shows the health status from the API through the rewrite
- [ ] Postgres runs in Docker and `/api/health/db` returns ok
- [x] CI passes on GitHub
- [x] `.env` is ignored; `.env.example` is complete
- [x] next-intl set up with a missing-key test
- [x] Walking skeleton live on Vercel + Supabase
- [x] ML library confirmed working on Vercel (or switched, with the decision recorded)

## Session log

**2026-12-21 (parts 1.1–1.5, 1.8, 1.9 done; not committed yet).** Built: monorepo layout, FastAPI skeleton (config, NullPool DB, UTC time helpers, JSON logs with request IDs, optional Sentry, /api/health and /api/health/db), Docker pgvector compose, Next.js 16 app with next-intl (bn/hi/en) and an /api rewrite, CI workflow, justfile (Makefile replaced by just; see docs/decisions.md D1). 20 API tests pass, 1 skipped (needs DB); lint, mypy, typecheck, i18n check and `next build` pass.
Verified locally: /api/health works directly and through the web rewrite; /bn, /hi, /en render; the browser shows "connected".
Skipped: DB health against a real database (Docker not installed); 1.6 commit and push (waiting for approval); 1.10 Vercel + Supabase deploy and 1.11 ML runtime check (need the human's accounts).
Open: the `make dev-*` items in the checklist are `just dev-*`; the CI run on GitHub happens after the first push.

**2026-12-22 (parts 1.6, 1.10 and 1.11 done).** Built: live web app, API (Vercel, Mumbai) and database (Supabase Free, Mumbai, Postgres 17.12, pgvector 0.8.2, Data API off); `/api/health/ml`.
Changed: pnpm pinned to 10 (D8), Postgres 17 locally and in CI (D10), scikit-learn instead of LightGBM because Vercel has no `libgomp` (D11), and a malformed `DATABASE_URL` can no longer leak part of the password into logs.
Measured on Vercel: API bundle 299 MB (309 MB with LightGBM); first ML request after a deploy 7.4 s (0.7 s import, 1.1 s model load, the rest is server start); 2.5 s when Vercel starts an extra server; about 1 s or less on a warm one.
Skipped: local Docker Postgres (Docker Desktop is not installed), so that checklist item stays open. `/api/health/db` is tested in CI and works in production.
Open: the first request after a quiet period is slow, so the UI needs a friendly loading state; Supabase pauses after 7 days without activity until the S14 job exists.
