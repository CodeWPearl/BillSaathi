# S02 — Database and Unified Bill Ledger

**Goal:** the single source of truth for each consumer: readings, bills, payments, deposits, appliances and cases.
**Prerequisites:** S01.

## Part 2.1 — Data model

```
Read CLAUDE.md. In api/app/models/, create SQLModel tables:
- Consumer: id, consumer_code (synthetic, format BS-XXXXXXX), name (synthetic), area, tariff_category, sanctioned_load_kw, language_pref (bn|hi|en), phone (synthetic), email (synthetic), telegram_chat_id nullable, created_at.
- Appliance: id, consumer_id, type (fan, light, fridge, ac, tv, geyser, pump, other), count, watts, hours_per_day, season (all|summer|winter).
- Meter: id, consumer_id, meter_no, model, installed_on, is_smart.
- Reading: id, meter_id, reading_date, value_kwh, source (actual|estimated|smart), reader_route.
- Bill: id, consumer_id, period_start, period_end, units, amount_breakdown (JSON line items), total, status (draft|held|issued|recast|paid), hold_reasons (JSON list), issued_at.
- Payment: id, consumer_id, bill_id nullable, gateway, gateway_txn_id, amount, paid_at, ledger_status (matched|debited_not_credited|duplicate|pending|unmatched).
- GatewayRecord: id, gateway, gateway_txn_id, consumer_code, amount, debited_at, status (raw feed from payment gateways).
- Deposit: id, consumer_id, amount, paid_on, refund_status (none|requested|approved|paid), refunded_on.
- Case: id, consumer_id, problem_type (one of the 14), state, channel, opened_at, due_at, escalation_level, summary.
- CaseEvent: id, case_id, at, actor (system|staff|consumer), event, payload JSON.
- AuditLog: id, at, engine, entity, entity_id, decision, details JSON.
- ProcessedMessage: channel, external_id (unique together), received_at (webhook idempotency).
- RateLimit: key, window_start, count (serverless-safe rate limiting).
- LlmUsage: day, provider, model, calls, tokens_in, tokens_out (daily budget tracking).
- PrepaidDeduction: id, consumer_id, day, units, amount_breakdown (JSON), balance_after (for optional prepaid smart-meter consumers).
Store every timestamp as timezone-aware UTC.
Use enums for every closed set. Add sensible indexes (consumer_code, bill period, gateway_txn_id unique per gateway).
```

## Part 2.2 — Migrations

```
Set up Alembic in api/ using the SQLModel metadata and DATABASE_URL from settings. Generate the initial migration, review it for correctness, and apply it to the local Docker database. Add make targets: migrate, makemigration name=..., db-reset (drops and recreates, local only, refuses to run if DATABASE_URL points at Supabase; use is_hosted_database() from app/core/db.py).
```

## Part 2.3 — Ledger service

```
Create api/app/core/ledger.py with a LedgerService class that provides: get_consumer_view(consumer_code) returning consumer, appliances, last 24 readings with source tags, last 12 bills, payments, deposits and open cases in one typed Pydantic response; consumption_history(consumer_id, months); seasonal_baseline(consumer_id, month) returning the household's own average for the same calendar month in previous years. Write unit tests with a small fixture dataset.
```

## Part 2.4 — Read API

```
Add a FastAPI router /api/consumers with GET /{consumer_code} (consumer view) and GET /{consumer_code}/history (monthly units with source tags). Add response models, 404 handling and tests. Add an AuditLog helper that every engine will use to record automatic decisions.
```

## Acceptance checklist

- [ ] Migration applies cleanly on an empty database
- [ ] `db-reset` refuses to touch a Supabase URL
- [ ] Consumer view returns everything in one call
- [ ] Tests pass

## Session log

_(fill in at the end)_
