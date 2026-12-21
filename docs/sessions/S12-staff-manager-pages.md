# S12 — Staff and manager pages

**Goal:** the screens CESC staff and managers would use every day, fast to scan and hard to misuse.
**Prerequisites:** S05, S06, S08, S10.

## Part 12.1 — Demo login

```
Set up Auth.js in web/ with a credentials provider for two demo roles (staff, manager) using passwords from env variables, AUTH_SECRET for sessions, and middleware protecting /staff/* and /insights. Forward a signed role token to the API and verify it in the FastAPI /api/staff router instead of the temporary header from S08. Add a clear "Demo environment, synthetic data" banner on all staff pages.
```

## Part 12.2 — Held bills queue

```
Using the Impeccable and frontend-design skills, build /staff/held-bills: a dense but calm table (consumer code, area, units vs baseline, reason badges, severity, age, case state) with filters by reason, area and severity, keyboard navigation, and a side sheet showing the evidence for the selected bill: usage chart with ceiling and baseline lines, reason explanations, and actions (book meter check, approve provisional bill, propose recast, release bill) with confirmation dialogs. Every action calls the API and shows an optimistic update with rollback on error.
```

## Part 12.3 — Single consumer view

```
Build /staff/consumer/[code]: header with consumer details and status pills; tabs for Overview (latest bill, open cases, disconnection check result with reasons), Readings (table and chart with source tags), Bills, Payments (with reconciliation status), Deposits, Timeline (all CaseEvents and AuditLog entries in one chronological feed). Add a global search box in the app shell for consumer codes.
```

## Part 12.4 — Disputes board

```
Build /staff/disputes: cases grouped by state with deadline countdowns (overdue in the warning colour), filters by problem type and escalation level, and a case detail page with timeline, evidence pack, recast approval and refund approval. Escalated cases are visually distinct without being alarming.
```

## Part 12.5 — Insights dashboard

```
Using the frontend skills and dataviz guidance, build /insights for managers: KPI row (bills checked, held, holds confirmed as faults, payments auto-resolved, cases resolved on time, estimated complaints avoided), held bills by reason over time, root causes by area (a ranked bar chart), meter models with the highest fault rate, gateway failure rates, and the estimated-reading share by reader route. Every number comes from an API endpoint backed by SQL; add those endpoints in a /api/insights router. Include an "as of" timestamp.
```

## Part 12.5A — Rule lookup panel

```
Build a rule-lookup panel available on every staff page (keyboard shortcut and a button in the app shell): staff type a question in any language, see a cited answer from /api/chat's policy route and the top passages from /api/kb/search with document, section, page and source link, and can attach a citation to the open case's evidence pack. Add /staff/knowledge listing all documents with version, effective date and ingestion date.
```

## Part 12.6 — Polish

```
Run /impeccable critique and /impeccable polish on every staff page. Screenshot each at 1440px and 1024px with Playwright. Fix density, alignment and any table that scrolls awkwardly. Verify all staff actions are keyboard accessible.
```

## Acceptance checklist

- [ ] Staff and manager roles protected; banner visible
- [ ] Held-bill actions work end to end
- [ ] Consumer timeline shows every automatic decision
- [ ] Insights numbers match the database

## Session log

_(fill in at the end)_
