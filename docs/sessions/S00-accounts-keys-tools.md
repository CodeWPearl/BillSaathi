# S00 — Accounts, keys and tools

**Goal:** every free account, key and tool ready before any code is written.
**You do most of this yourself.** Claude Code can run the install commands.

## Part 0.1 — Install local tools (you)

Install: Git, Node.js 20+ with `pnpm` (`npm i -g pnpm`), Python 3.12, `uv` (Python package manager), Docker Desktop, VS Code, Claude Code.
Optional: Ollama (only if your laptop has 8 GB+ RAM).

Check with Claude Code:

```
Check that git, node, pnpm, python3.12, uv and docker are installed and print their versions. Tell me exactly what is missing and the install command for my operating system. Do not install anything without asking.
```

## Part 0.2 — Create free accounts and keys (you)

Create each one with a normal free account. If any sign-up asks for a credit card, stop and skip it.

| # | Service | What to get | Env variable |
| --- | --- | --- | --- |
| 1 | GitHub | Account + empty **public** repo `billsaathi` | — |
| 2 | Google AI Studio | Gemini API key | `GEMINI_API_KEY` |
| 3 | Mistral (La Plateforme) | Free API key (phone verification) | `MISTRAL_API_KEY` |
| 4 | Supabase | Free project (region Mumbai) → transaction-pooler and session-pooler connection strings; Data API turned off | `DATABASE_URL`, `DATABASE_URL_DIRECT` (production) |
| 5 | Vercel | Hobby account, sign in with GitHub | — |
| 6 | Telegram | @BotFather → `/newbot` → token | `TELEGRAM_BOT_TOKEN` |
| 7 | Meta for Developers | App + WhatsApp product → test number, token, phone number ID | `WHATSAPP_TOKEN`, `WHATSAPP_PHONE_ID`, `WHATSAPP_VERIFY_TOKEN` |
| 8 | Resend (or Gmail) | Resend free API key, or a Gmail app password | `RESEND_API_KEY` or `SMTP_USER` / `SMTP_PASSWORD`, plus `EMAIL_FROM` |
| 9 | Cloudflare | Free account → Turnstile widget (site key and secret key) | `TURNSTILE_SITE_KEY`, `TURNSTILE_SECRET_KEY` |
| 10 | Sentry (optional) | Only if a free plan without a card is available | `SENTRY_DSN` |

Also generate two random secrets (any long random strings): `JOBS_SECRET` (for the scheduler) and `AUTH_SECRET` (for staff login), and two demo passwords: `STAFF_PASSWORD` and `MANAGER_PASSWORD`.

Keep all values in a password manager. You will put them into `.env` in S01 and into Vercel in S14.

## Part 0.3 — Install Claude Code skills and MCP servers

1. **Impeccable**: follow impeccable.style/installation for Claude Code (project-level install into `.claude/`).
2. **Anthropic frontend-design**: in Claude Code run `/plugin`, find frontend-design in Anthropic's marketplace, install.
3. **shadcn MCP** (run inside `web/` after S01 creates it): `pnpm dlx shadcn@latest mcp init --client claude`
4. **Playwright MCP**: `claude mcp add playwright npx @playwright/mcp@latest`
5. Optional audits: `npx skills add vercel-labs/agent-skills` (web-design-guidelines, react best practices). Read each SKILL.md before installing.

Prompt to verify:

```
List the skills and MCP servers available to you in this project. Confirm that Impeccable, frontend-design, shadcn MCP and Playwright MCP are available. Do not proceed with any other work.
```

## Part 0.4 — Collect the tariff (you)

Find the latest WBERC tariff order for CESC (domestic LT category). Note: slab boundaries, rate per slab, fixed/meter charges, fuel adjustment (MVCA) rule, rebate and late-payment rules. Also run CESC's online bill calculator for 50, 100, 150, 200, 300, 400, 500, 750 and 1,000 units and save the totals in a small table. These become the test cases in S03.

## Part 0.5 — Collect public documents for RAG (you)

Download the public documents BillSaathi's RAG will answer from, and keep them on your laptop (they go into `data/knowledge/sources/`, which is not committed):
- The latest WBERC tariff order for CESC.
- WBERC electricity supply code regulations (the rules on billing, meter testing, disconnection notices and grievances).
- CESC's public customer policy or citizen's charter, and any public FAQ pages (save as PDF or HTML).

For each, note in a small list: title, source URL, publisher, effective date. Use only public documents; no logins, no scraping.

## Part 0.6 — Human-written test messages (you)

Ask 10–20 friends or family members to each write 5 short billing complaints or questions the way they would really type them: Bengali script, Hindi, English and Romanised Bengali, with typos and all. Do not show them the AI-written examples. Aim for about 100 messages and label each with one of the 14 problem types yourself. Save them as `eval/human_complaints.jsonl` (no real consumer numbers or personal details). This set is never used for training or tuning; it is the honest test.

Also find one native Bengali speaker and one native Hindi speaker willing to review UI text and templates in week 6.

## Acceptance checklist

- [ ] All tools installed and versions printed
- [ ] Public RAG documents downloaded and listed with source URLs
- [ ] About 100 human-written test messages collected and labelled
- [ ] Native-speaker reviewers lined up
- [ ] All 8 accounts created, no card entered anywhere
- [ ] Keys stored safely (not in any file inside the repo)
- [ ] Impeccable, frontend-design, shadcn MCP, Playwright MCP available
- [ ] Tariff notes and 9 calculator test totals saved

## Session log

**2026-12-21 (in progress).** Built: tool check; installed pnpm 12.30, uv 0.14, just 1.59 and Python 3.12.16 (through uv). Git 2.56 and Node 22 were already present.
Skipped: Docker Desktop (needs an admin install by the human); accounts and keys (0.2); skills and MCP servers (0.3).
Open: tariff notes and the 9 totals (0.4), RAG documents (0.5) and human-written test messages plus reviewers (0.6) must be collected by the human. Claude can draft the tariff values and the document list from public WBERC sources for checking.
