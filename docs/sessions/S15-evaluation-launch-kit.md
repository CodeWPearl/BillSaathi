# S15 — Evaluation report and launch kit

**Goal:** turn the working system into evidence that gets you an interview.
**Prerequisites:** S14.

## Part 15.1 — Results report

```
Run every evaluation script (prebill, reconcile, intake, explainer, rag) against the final code and the fixed seed. Write docs/results.md: one table per engine with the measured numbers, the targets from the plan, where it misses and why, and how the data was generated. Report each engine on three sets: the synthetic test split, the human-written set (eval/human_complaints.jsonl) and the shifted stress-test data, and explain the differences. Be honest; include failure examples. Update the landing page results section from the JSON files.
```

## Part 15.2 — README

```
Rewrite README.md for a technical recruiter who has 3 minutes: one-line pitch, a 20-second demo GIF placeholder, the problem with 3 real public examples (described, not copied), what BillSaathi does, an architecture diagram in Mermaid, the measured results table, the tech stack, how to run locally in 5 commands, how it is deployed at ₹0, design decisions (LLM never computes money, grounded RAG with citations and "not found", hybrid search, synthetic data, provider fallback, local private mode), limitations (domestic customers only; prepaid smart meters partly covered; WhatsApp 24-hour rule; results on synthetic and small human-written data), and the disclaimer. Keep it scannable.
```

## Part 15.3 — Demo video script

```
Write docs/demo-script.md for a 3-minute screen recording: second-by-second script covering the five demo scenarios, what to click, what to say (in simple English with one Bengali moment), and the closing line about running privately inside a utility. Also write a 30-second version for LinkedIn.
```

## Part 15.4 — One-page case study

```
Write docs/case-study.md as a one-page case study for CESC readers: the billing problem, the approach, the results, how it could run inside a utility (on its own servers with a local model), and a 4-week pilot proposal. Plain language, no hype, no claims about CESC's internal systems. Then export it to PDF.
```

## Part 15.5 — Outreach pack

```
Create docs/outreach.md with: the LinkedIn connection notes and the email draft from the project plan, updated with the live demo URL, GitHub URL, video URL and the real measured numbers; and a checklist of what to send to whom and when.
```

## Acceptance checklist

- [ ] Results measured and published honestly
- [ ] README readable in 3 minutes
- [ ] Demo video recorded (by you) from the script
- [ ] Case study PDF and outreach pack ready

## Session log

_(fill in at the end)_
