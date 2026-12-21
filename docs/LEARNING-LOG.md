# Learning log

One section per working session. Read this before interviews.

---

## S00 + S01 — Tools, repo scaffold and CI (2026-12-21)

### 1. Session summary
We installed the missing tools (pnpm, uv, just, Python 3.12) and built the skeleton of the whole project in one repository (a *monorepo*):
- a **FastAPI** back end (`api/`) with settings, a database connection, JSON logging, request IDs, health checks and 21 tests;
- a **Next.js** front end (`web/`) in Bengali, Hindi and English, which shows whether the API is reachable;
- a **Docker** file for local Postgres with the pgvector extension;
- a **GitHub Actions** CI pipeline that lints, type-checks, tests and builds both apps on every push.

### 2. How it fits
```
 Browser ──► Next.js (web/)  ──/api/* rewrite──►  FastAPI (api/)  ──►  Postgres + pgvector
   bn/hi/en pages              one public URL       health, later all      Docker locally,
   TanStack Query                                   engines + LLM tools    Supabase in production
                     GitHub Actions CI checks both apps on every push
```
Everything later (ledger, calculator, guard, reconciler, LLM, RAG) plugs into `api/app/...`; every screen plugs into `web/app/[locale]/...`.

### 3. Key concepts learned
- **Monorepo:** one Git repository holding several apps (`api/`, `web/`). One CI, one history, and changes that touch both sides go in one commit.
- **uv:** a fast Python package and version manager. `uv add x` records a dependency in `pyproject.toml` and pins exact versions in `uv.lock`; `uv run cmd` runs inside the project's virtual environment.
- **pydantic-settings:** a class whose fields are read from environment variables. Missing or wrong values fail at startup, not halfway through a request. `SecretStr` hides keys in logs and `repr()`.
- **NullPool:** SQLAlchemy opens a fresh DB connection per use and closes it. On serverless hosting, where instances freeze at any time, held connections would leak; Supabase's *transaction-mode pooler* (Supavisor, port 6543) does the pooling server-side instead. Because that pooler swaps server connections between transactions, prepared statements are turned off (`prepare_threshold=None`).
- **Request ID + JSON logs:** every request gets an ID (sent back in the `X-Request-ID` header) and every log line is one JSON object. When a user reports a problem, you search the logs for that one ID.
- **Next.js rewrite:** `/api/:path*` on the web app is forwarded to the API. The browser sees one domain, which means no CORS problems and no API keys in the browser.
- **next-intl:** keeps all UI text in `messages/{bn,hi,en}.json`. A script fails CI if any key is missing in one language.
- **CI service container:** GitHub Actions starts a real Postgres beside the test job, so database tests run against the same engine as production.

### 4. Commands I should know
| Command | What it does |
| --- | --- |
| `just` | Lists every task in the justfile |
| `just db-up` / `just db-down` | Starts / stops local Postgres in Docker |
| `just dev-api` | Runs FastAPI with auto-reload on :8000 (docs at `/docs`) |
| `just dev-web` | Runs Next.js on :3000 |
| `just check` | Everything CI runs: lint, format check, mypy, typecheck, tests |
| `uv add <pkg>` / `uv add --group dev <pkg>` | Adds a runtime / dev-only Python dependency |
| `uv run pytest -k health` | Runs only the tests whose name contains "health" |
| `pnpm add <pkg>` | Adds a web dependency |
| `pnpm test:i18n` | Checks that all three language files have the same keys |
| `curl -i localhost:8000/api/health` | Shows the health response and its headers (look for `x-request-id`) |

### 5. Decisions and trade-offs
See `docs/decisions.md` (D1–D6). In short: `just` over `make` (works on Windows); Python pinned to 3.12; Next.js 16's new `proxy.ts` and generated route types; the locale is always in the URL so pages can be static; Sentry stays optional.

### 6. Interview questions
1. **Why NullPool with Supabase's pooler, and why disable prepared statements?** Serverless functions freeze between requests, so a client-side pool keeps dead connections. NullPool plus Supabase's transaction-mode pooler gives one short connection per request, with pooling done on the server. In transaction mode each transaction may land on a different server connection, so a statement prepared on one connection is missing on the next; psycopg's automatic preparing is switched off.
2. **How do you keep secrets out of the repo?** `.env` is git-ignored; `.env.example` lists every name with no values, and a test fails if a value appears in it. Settings use `SecretStr`, and the health check never returns driver error text.
3. **Why proxy `/api` through Next.js instead of calling the API directly?** One origin for users, no CORS in production, and LLM keys stay on the server.
4. **What does your CI do, and why run Postgres in it?** Ruff, mypy and pytest for the API against a pgvector Postgres service; lint, typecheck, i18n check and a production build for the web app. It tests against the real database engine rather than SQLite, which behaves differently.
5. **How do you trace one user's failing request?** The middleware gives every request an ID, logs it with method, path, status and duration as JSON, and returns it in `X-Request-ID`, so support can ask for that ID and find every log line.

### 7. Try it yourself
Add an endpoint `GET /api/health/time` that returns the current time in UTC and in Kolkata, using `utcnow()` and `format_local()` from `app/core/timeutil.py`. Write a test for it, then run `just check` until everything is green.
