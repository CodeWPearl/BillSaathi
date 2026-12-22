# BillSaathi

An AI billing-resolution prototype for a Kolkata electricity utility: it checks every bill before it is sent, reconciles payments automatically, explains bills in Bengali, Hindi and English, and tracks every dispute to closure.

> Independent prototype. Not affiliated with CESC. Synthetic data.

## Status

Work in progress: the skeleton is live at https://billsaathi-web-two.vercel.app; features come next. See `docs/sessions/` for the build plan and `docs/LEARNING-LOG.md` for notes.

## Local development

Prerequisites: Git, Node.js 20+, pnpm, uv, Docker Desktop, [just](https://github.com/casey/just).

```bash
cp .env.example .env      # then fill in local values
just db-up                # start Postgres (pgvector) in Docker
just dev-api              # FastAPI on http://localhost:8000
just dev-web              # Next.js on http://localhost:3000
just test                 # run all tests
just lint                 # lint + typecheck everything
```
