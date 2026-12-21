# S03 — Deterministic tariff calculator

**Goal:** the only component allowed to produce rupee amounts. Fully tested, explainable line by line.
**Prerequisites:** S02, plus your tariff notes and 9 test totals from S00 part 0.4.

## Part 3.1 — Tariff file

```
Read CLAUDE.md rule 8. Create data/tariff/cesc_tariff.yaml holding a list of tariff versions (tariffs change over time), each with: version, source (name and date of the WBERC order), effective_from, effective_to, category domestic_lt with slabs (from_units, to_units, rate_per_unit), fixed_charge rules, meter_rent, fuel_adjustment (MVCA) as a per-unit rate with its effective period, rebate rule (percentage and condition), late_payment rule, and taxes or duties if any. I will give you the real values. Until I do, fill each value with a clearly fake number and the comment "# PLACEHOLDER - verify against WBERC order". Add a Pydantic schema that validates the file and fails loudly on gaps or overlapping slabs or overlapping version dates. Add select_tariff(period_start, period_end) that returns the version in force for a bill period, and splits the bill pro rata by days when a period spans two versions (if the tariff order says so; otherwise use the version in force at period end, as a configurable rule).
```

Then paste your real values: `Here are the verified tariff values: ... Replace the placeholders and remove the placeholder comments only for the values I gave you.`

## Part 3.2 — Calculator engine

```
Create api/app/core/calculator/ with a pure function compute_bill(units: Decimal, days_in_cycle: int, tariff: Tariff, arrears: Decimal = 0, paid_on_time: bool = True, is_estimated: bool = False) that returns a BillBreakdown: ordered line items (label_en, label_bn, label_hi, units, rate, amount), subtotal, total, and the slab the bill landed in. Use Decimal everywhere, round only at the final step using the rule in the tariff file, and pro-rate slabs by days_in_cycle if the tariff order requires it (make this a tariff-file flag). No I/O, no randomness, no LLM.
```

## Part 3.3 — Explain the difference between two bills

```
Add compare_bills(previous: BillBreakdown, current: BillBreakdown) that decomposes the change in total into: units effect, slab effect (extra cost caused only by crossing into a higher slab), fuel adjustment effect, arrears, late fee and rebate effects, and cycle-length effect. The components must add up exactly to the total difference; add an assertion and a test for that. This function powers the "Why is my bill high?" explanation.
```

## Part 3.4 — Tests against the official calculator

```
Create api/tests/test_calculator.py. Add a parametrised test using the 9 unit values and totals I will paste below from CESC's online bill calculator. Also add property tests: total never negative, total increases with units, compare_bills components always sum to the difference, slab boundaries behave correctly at to_units and to_units + 1. Here are the official totals: <PASTE YOUR TABLE>
```

## Part 3.5 — Calculator API

```
Add POST /api/calculator/compute and POST /api/calculator/compare endpoints with request and response models, plus tests. Responses include the tariff version and a flag pending_verification when any placeholder value remains.
```

## Acceptance checklist

- [ ] Tariff file validates; placeholders are flagged
- [ ] All 9 official test cases match (or mismatches are explained in the session log)
- [ ] compare_bills components always sum exactly
- [ ] No floats anywhere in money code

## Session log

_(fill in at the end)_
