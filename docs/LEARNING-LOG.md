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

---

## S01 (part 2) — First deployment and ML check (2026-12-22)

### 1. Session summary
We put the empty skeleton online: the website and API on Vercel, the database on Supabase. Then we tested whether our ML libraries run there. Doing this in week 1 exposed four problems while the app was still tiny.

### 2. How it fits
```
Browser -> web (Vercel) --/api rewrite--> api (Vercel, Mumbai) --port 6543--> Supabase pooler -> Postgres 17
                                              |
                                              +-- /api/health/ml -> scikit-learn model file in the bundle
GitHub push to main -> CI tests; Vercel redeploys both apps
```

### 3. Key concepts learned
- **Walking skeleton:** the thinnest version that touches every layer (web, API, database, ML). It finds platform problems before features depend on them.
- **Environment variables are read at deploy time:** saving a new value in Vercel changes nothing until the next deployment.
- **Connection string:** `postgresql://user:password@host:port/database`. `@`, `/`, `#` and `:` have meaning in it, so a password containing them must be percent-encoded (`@` becomes `%40`) or avoided.
- **Secrets can leak through errors:** the driver read half a password as a host name and printed it in an error message. We now reject such a URL before the driver sees it, and a test proves nothing leaks. An exposed secret must be replaced, not just hidden.
- **System library:** a Python package can depend on operating-system files. LightGBM needs `libgomp`; Vercel does not have it, so the import fails although `pip install` succeeds.
- **Cold start:** after a quiet period the platform starts a new server for the first request. Our first ML request after a deploy took 7.4 s, one on an extra new server 2.5 s, and warm ones about 1 s or less.
- **Lazy import:** scikit-learn is imported inside the function that needs it, so other endpoints do not pay for it.

### 4. Commands I should know
| Command | What it does |
| --- | --- |
| `curl -s https://billsaathi-api.vercel.app/api/health/db` | Asks the live API whether it can reach the database |
| `curl -s https://billsaathi-api.vercel.app/api/health/ml` | Shows whether the ML library works, with import and load times |
| `uv remove <pkg>` | Removes a Python dependency and updates `uv.lock` |
| `uv run python ml/build_healthcheck_models.py` | Rebuilds the dummy model (run from `api/`) |
| `gh run list -L 1` | Shows the latest CI run |

### 5. Decisions and trade-offs
See `docs/decisions.md` D7-D11. The main one: scikit-learn `HistGradientBoosting` replaces LightGBM. We give up some options and keep free, simple hosting.

### 6. Interview questions
1. **Why deploy an almost empty app?** To test the platform's limits early. We found a package manager mismatch, a password parsing bug and a missing system library before any feature depended on them.
2. **Why did you drop LightGBM?** It needs `libgomp.so.1`, which Vercel's Python runtime lacks. scikit-learn's histogram gradient boosting is a similar algorithm and loaded there, which we proved with a deployed endpoint.
3. **How did a password reach your logs, and what did you do?** An unescaped `@` made the driver treat the rest of the password as the host name and print it. We replaced the password, added a check that fails with a safe message, and wrote a regression test with a fake password.
4. **Why two database URLs?** The app uses the transaction pooler (port 6543), which suits many short serverless requests. Migrations use the session pooler (port 5432), which keeps one connection for the whole session.
5. **How do you handle cold starts?** Keep heavy imports lazy, keep the API and database in the same region, and show a loading state in the UI.

### 7. Try it yourself
Open `/api/health/ml` on the live API after an hour without visits and write down `import_ms` and the total time. Then refresh. Explain in two sentences why the second number is so much smaller.
