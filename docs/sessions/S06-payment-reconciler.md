# S06 — Payment Reconciler and disconnection guard

**Goal:** "money debited but bill unpaid" fixed automatically, duplicates caught, and nobody disconnected while a check is open.
**Prerequisites:** S04 (S05 helpful).

## Part 6.1 — Matching engine

```
Read CLAUDE.md. In api/app/engines/reconciler/, implement reconcile(window_start, window_end) that matches GatewayRecord rows to Payment and Bill rows by gateway_txn_id first, then by consumer_code + amount + time tolerance (configurable, default 48 hours). Classify every gateway record as MATCHED, DEBITED_NOT_CREDITED, DUPLICATE, PENDING or UNMATCHED. It must be idempotent (running twice changes nothing). Log every decision to AuditLog.
```

## Part 6.2 — Automatic fixes

```
For DEBITED_NOT_CREDITED with a successful gateway status: create the Payment, mark the bill paid, write a CaseEvent if a case exists, and queue a receipt notification. For DUPLICATE: record it, create a refund-or-carry-forward choice for the consumer (default carry forward after 7 days), and queue a notification. Never auto-refund money; refunds are marked for staff approval. Tests for each path, including partial amounts.
```

## Part 6.3 — Disconnection guard

```
Create api/app/engines/dispute/disconnection_guard.py with can_disconnect(consumer_id) -> Decision(allowed: bool, reasons: list). Disallow when: an open case exists for that bill, a reconciliation is pending or debited-not-credited for that consumer, a held bill exists, or no valid disconnection notice was served at least the configured number of clear days before (default 15). Add tests for each rule. Expose GET /api/consumers/{code}/disconnection-check.
```

## Part 6.4 — Scheduled job endpoint

```
Add POST /api/jobs/reconcile protected by the JOBS_SECRET header (constant-time comparison, 401 otherwise). It reconciles the last 72 hours and returns counts by status. Then create .github/workflows/reconcile.yml that runs every 30 minutes at :00 and :30 UTC (free database budget, see CLAUDE.md) and on manual dispatch, calling the deployed endpoint with the secret from GitHub Actions secrets (API_URL, JOBS_SECRET). Note in comments that GitHub schedules can run a few minutes late. Also add reconcile_consumer(consumer_id) that reconciles one consumer's last 72 hours instantly, and call it whenever a consumer asks about a payment, so nobody waits for the schedule.
```

## Part 6.5 — Evaluation

```
Create eval/reconcile_eval.py measuring, against the S04 labels: share of anomalies auto-resolved, misclassifications, and duplicate detection rate. Save to eval/results/reconcile.json with a markdown summary. Target: 95%+ auto-resolved.
```

## Acceptance checklist

- [ ] Reconciliation is idempotent and logged
- [ ] The "₹980 debited, shown as failed" scenario auto-credits and blocks disconnection
- [ ] Scheduled workflow file ready (activated in S14)
- [ ] Evaluation numbers saved

## Session log

_(fill in at the end)_
