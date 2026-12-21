# S05 — Pre-Bill Guard

**Goal:** stop wrong bills before they are sent, with a clear reason, and prove it with measured numbers.
**Prerequisites:** S04.

## Part 5.1 — Rule checks

```
Read CLAUDE.md glossary. In api/app/engines/prebill_guard/, implement five checks as separate pure functions, each returning pass or a Hold(reason_code, evidence, severity):
1. ESTIMATED_SLAB_JUMP: an estimated reading must never push a bill into a higher slab than the household's seasonal baseline would.
2. ABOVE_APPLIANCE_CEILING: units above 1.3 x the appliance-based maximum for the cycle.
3. SEASONAL_OUTLIER: units above 1.8x the household's own average for the same month in previous years (configurable).
4. METER_PATTERN_FAULT: flat readings for 3+ cycles, negative consumption, or units recorded when appliance load is near zero.
5. SLAB_EFFECT_LARGE: slab effect from compare_bills above a configurable share of the increase.
Thresholds live in a config file. Every decision is written to AuditLog. Unit-test each check, including boundary values.
```

## Part 5.2 — ML anomaly model

```
In api/ml/, train an Isolation Forest (and compare against a LightGBM classifier trained on the labelled faults with a time-based split) on features: units, ratio to seasonal baseline, ratio to appliance ceiling, month, reading source, months since meter change, rolling volatility. Use the ML library proven to load on Vercel in S01 part 1.11, and import it lazily. Track runs with MLflow locally. Save the chosen model with joblib to api/ml/artifacts/ (keep it under 5 MB). Add the model score as a sixth signal that can raise severity but never holds a bill on its own without a rule reason.
```

## Part 5.3 — Guard orchestration

```
Create PreBillGuard.check(bill) that runs all checks, combines results, sets bill.status to held or issued, stores hold_reasons, and, for held bills, creates a Case with state METER_CHECK_BOOKED or INVESTIGATING depending on reason, and queues a consumer notification ("Your bill is being verified, no payment needed yet"). For ESTIMATED_SLAB_JUMP, issue a provisional bill at the baseline level instead of holding. Add tests for each path.
```

## Part 5.4 — Evaluation

```
Create eval/prebill_eval.py that runs the guard over all generated bills and reports, per fault type and overall: recall, precision and false-hold rate on correct bills, plus a confusion table. Save results to eval/results/prebill.json and a short markdown summary. Targets: recall 90%+, false-hold under 2%. If targets are missed, tune thresholds on a validation split only, then report test-split numbers. Never tune on the test split.
```

## Part 5.5 — API

```
Add endpoints: POST /api/guard/check/{bill_id}, GET /api/guard/held (paginated, filter by reason and area), GET /api/guard/held/{bill_id} with evidence for the staff UI. Tests included.
```

## Acceptance checklist

- [ ] Five checks + model working and tested
- [ ] The "no fridge, no AC, 509 units" scenario is held with ABOVE_APPLIANCE_CEILING
- [ ] Evaluation numbers saved and honest
- [ ] Held-bills API ready for the staff UI

## Session log

_(fill in at the end)_
