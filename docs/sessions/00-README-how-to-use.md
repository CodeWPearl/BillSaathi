# How to use these session files with Claude Code

These files turn the BillSaathi plan into 17 working sessions (S00–S15, plus S07A for RAG, done right after S07). Each session has parts, and each part has a copy-paste prompt for Claude Code.

## One-time setup

1. Create an empty folder `billsaathi/` and open it in your terminal.
2. Copy `CLAUDE.md` into the folder root. Claude Code reads it automatically at the start of every conversation.
3. Copy all `S00`–`S15` files into `billsaathi/docs/sessions/`.
4. Do **S00 yourself** (it is mostly accounts, keys and installing tools). Claude Code can help with the installs.

## Working rhythm

- **One session = one Claude Code conversation.** Start a fresh conversation (`/clear`) for each session so context stays clean.
- **Start every session with:**

  ```
  Read CLAUDE.md and docs/sessions/<SESSION FILE>. Summarise the goal, list the parts, and flag anything blocking before you start. Do not write code yet.
  ```

- **Then run the parts one by one** by pasting the prompt under each part. Review what it did before moving on.
- **End every session with:**

  ```
  Run all tests, lint and typecheck. Tick the acceptance checklist in docs/sessions/<SESSION FILE>, write the session log at the bottom, and commit with a Conventional Commit message.
  ```

- If something breaks, paste the error and say: `Fix this without changing behaviour that the tests already cover.`

## Session map

| Session | Name | Main output |
| --- | --- | --- |
| S00 | Accounts, keys and tools | Free accounts, API keys, Claude Code skills installed |
| S01 | Repo scaffold and CI | Monorepo, Docker Postgres, CI pipeline |
| S02 | Database and ledger | Schema, migrations, ledger service |
| S03 | Tariff calculator | Deterministic bill engine with tests |
| S04 | Synthetic data | 5,000 households, 24 months, labelled faults, payments, complaints |
| S05 | Pre-Bill Guard | 5 checks + ML model + measured recall |
| S06 | Payment Reconciler | Matching, auto-credit, duplicates, disconnection guard, scheduler |
| S07 | LLM layer | Provider interface, intake classifier, explainer with tool calling |
| S07A | RAG knowledge base | Tariff order, regulations and customer policy searchable with cited answers |
| S08 | Dispute and Account engine | Case workflow, deadlines, escalation, document check, refunds |
| S09 | Channels and email | Telegram, WhatsApp, email notifications |
| S10 | Design system and landing page | Premium visual identity, tokens, landing page |
| S11 | Consumer pages | `/chat`, `/bill/[id]` |
| S12 | Staff and manager pages | Held bills, consumer view, disputes, insights, demo login |
| S13 | Quality, security, accessibility | Playwright tests, audits, fixes |
| S14 | Deployment | Live on Vercel + Supabase, webhooks, scheduled jobs |
| S15 | Evaluation and launch kit | Results report, README, demo video script, case study |

## Time guide

About 6–7 weeks at 2–3 hours a day: S00–S03 week 1, S04–S05 week 2, S06–S07 week 3, S07A–S08 week 4, S09–S10 week 5, S11–S12 week 6, S13–S15 week 7.

## Deploy early

S01 now ends with a walking-skeleton deployment and an ML runtime check on Vercel, so free-tier problems show up in week 1. Keep the GitHub repository public.

## Learning mode

`CLAUDE.md` ends with a "Learning mode" section, so Claude Code explains every step, command and test as it works and writes `docs/LEARNING-LOG.md` after each session. Read that log before interviews.

## Rules worth repeating to Claude Code if it drifts

- "The LLM never computes money. Use the calculator tool."
- "Synthetic data only."
- "Free tier only. Stop and tell me if something needs payment."
- "Use the Impeccable skill. This must not look like generic AI output."
