# S04 — Synthetic data generator

**Goal:** realistic, reproducible, labelled data that lets you measure every engine honestly.
**Prerequisites:** S03.

## Part 4.1 — Households and appliances

```
Read CLAUDE.md. In data/generator/, build a seeded generator (single --seed flag, default 42) that creates 5,000 synthetic consumers across 15 named Kolkata-style areas (generic names, no real addresses), with Bengali, Hindi and English language preferences in roughly 60/25/15 proportion. Assign appliance profiles from 6 archetypes: minimal (fans and lights only), basic (adds TV), standard (adds fridge), comfortable (adds 1 AC), heavy (2+ ACs, geyser), small shop. Use realistic wattages and usage hours per season. Use Faker only for synthetic names and phone numbers.
```

## Part 4.2 — 24 months of readings

```
Generate 24 months of monthly meter readings per consumer from the appliance profile multiplied by a Kolkata seasonal curve (summer AC peak April to June, humid monsoon July to September, mild winter December to February) plus noise. Tag about 6% of readings as estimated, concentrated in monsoon months and specific reader routes, and 15% of consumers as smart-meter consumers in the last 6 months. Compute bills with the S03 calculator.
```

## Part 4.2A — Prepaid smart-meter consumers (optional)

```
Mark about 5% of the smart-meter consumers as prepaid. Generate daily deductions from their daily smart-meter readings using the calculator's per-unit rates and fixed charges spread per day, a running balance with recharges, and a few injected anomalies (double deduction on one day, deduction on a zero-consumption day). Label the anomalies.
```

## Part 4.3 — Injected, labelled faults

```
Inject faults into about 3% of bills and record each in a labels table (bill_id, fault_type, injected_value, true_value): estimated reading spike, jumping meter (units recorded at near-zero load), impossible units for a minimal household, slab jump caused by an estimated reading, sudden huge bill (5x to 15x), smart-meter bill shock after installation. Keep fault types roughly balanced. The labels table must never be readable by the engines at runtime; it is only for evaluation.
```

## Part 4.4 — Payments and gateway feed

```
Generate payments and a separate gateway feed (UPI, card, net banking, wallet) for each issued bill. Inject: debited-not-credited cases (gateway success, no ledger entry), delayed postings, double payments, and amount mismatches, each labelled. Also generate security deposits and a small set of name-change cases with pending refunds.
```

## Part 4.5 — Complaint messages

```
Create eval/complaints.jsonl with 1,500 synthetic complaint messages across the 14 problem types in Bengali script, Hindi, English and mixed Romanised Bengali ("bill keno eto beshi, fridge AC kichu nei"), each with the label, language and any consumer_code mentioned. Write them yourself from the 14 problem patterns in CLAUDE.md; do not copy real complaints. Hold out 300 as a test set.
```

## Part 4.6 — Load into the database

```
Add a CLI: uv run python -m data.generator --seed 42 --out data/out and uv run python -m data.generator.load --db $DATABASE_URL. Loading must be idempotent. Print a summary table: consumers, readings, bills, faults by type, payments by status, complaints by type. Add a small --size small option (200 consumers) for tests and the production demo database.
```

## Part 4.7 — Stress-test datasets

```
Add a --shift option to the generator that creates out-of-distribution test data: heavier monsoon estimation, different appliance mixes, a new meter model with a higher fault rate, and noisier readings. Generate one shifted dataset into data/out/shifted/. It is used only for evaluation in S15, never for training or tuning.
```

## Acceptance checklist

- [ ] Same seed produces identical data
- [ ] Faults and payment anomalies are labelled and balanced
- [ ] Complaint set covers all 14 types in all language styles
- [ ] Local database loaded; small dataset available for production

## Session log

_(fill in at the end)_
