# S14 — Deployment: Vercel, Supabase, webhooks and scheduler

**Goal:** a live, always-on public demo at ₹0.
**Prerequisites:** S13. Vercel and Supabase accounts from S00.

## Part 14.1 — Production database

```
Prepare production on Supabase (the project already exists from S01 part 1.10): use the transaction-mode pooler string (port 6543) as DATABASE_URL and the session-mode pooler string (port 5432) as DATABASE_URL_DIRECT in a separate .env.production file (ignored by git), confirm the Data API is turned off, enable pgvector (CREATE EXTENSION IF NOT EXISTS vector WITH SCHEMA extensions), run Alembic migrations against it, load the small synthetic dataset (--size small), and load the RAG knowledge base by reusing the cached embeddings from S07A so production ingestion costs no extra embedding calls. Check total storage stays well under the free limit. Confirm db-reset refuses to run against it. Do not print the connection string.
```

## Part 14.2 — Vercel project for the API

```
Prepare api/ for Vercel's Python runtime: confirm FastAPI is detected (entrypoint configuration in pyproject.toml), exclude tests, eval data, MLflow runs and large files from the bundle, and check the total bundle is well under 500 MB. List every environment variable the API needs in production. Give me step-by-step instructions to create a Vercel project with root directory api/, set the variables in Project Settings, and deploy. Do not run vercel deploy yourself.
```

## Part 14.3 — Vercel project for the web app

```
Prepare web/ for Vercel: set API_BASE_URL to the API project's production URL so the /api/* rewrite works, set AUTH_SECRET and demo passwords, and make sure no server-only secret is exposed to the client (no NEXT_PUBLIC_ prefix on secrets). Give me step-by-step instructions to create the second Vercel project with root directory web/ and deploy. After deploy, add the web domain to the API's allowed CORS origins.
```

## Part 14.4 — Webhooks and scheduler

```
Write and run (with my confirmation) the scripts to register the Telegram webhook and the WhatsApp webhook against the production API URL. Then tell me exactly which GitHub Actions secrets to add (API_URL, JOBS_SECRET) and enable .github/workflows/reconcile.yml. Trigger it once manually and show me how to read the run log.
```

## Part 14.5 — Smoke tests in production

```
Write scripts/smoke.sh that checks the production deployment: /api/health, /api/health/db, a calculator call, a chat call with a synthetic consumer, a cited rule question, the held-bills endpoint with a staff token, and that the landing page loads. Run it and report results. Then use Playwright to screenshot the production /, /chat and /staff/held-bills pages.
```

## Part 14.5A — Demo reset and heartbeat

```
Add POST /api/jobs/demo-reset (JOBS_SECRET, only when DEMO_RESET_ENABLED=true) that restores the demo database to the seed state, and .github/workflows/maintenance.yml with: a nightly demo reset at 20:30 UTC (02:00 IST), and a monthly job that commits a heartbeat file (docs/status/heartbeat.md with the date) so GitHub keeps scheduled workflows enabled. Trigger both once manually and confirm.
```

## Part 14.6 — Free-tier safety

```
Document in docs/operations.md: every service used, its free-tier limits as checked today, what happens when a limit is hit, and how the app degrades (cached demo answers, Mistral fallback, template explanations). Add a status section to the landing page footer showing the LLM provider in use.
```

## Acceptance checklist

- [ ] Live URL works end to end; staff login works
- [ ] Telegram and WhatsApp bots answer from production
- [ ] Reconcile job runs every 30 minutes; nightly reset and monthly heartbeat work
- [ ] No secret visible in the browser or the repo
- [ ] ₹0 spent; no card added anywhere

## Session log

_(fill in at the end)_
