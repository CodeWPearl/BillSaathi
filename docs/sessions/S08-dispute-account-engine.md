# S08 — Dispute and Account engine

**Goal:** every complaint becomes a tracked case with deadlines, evidence and automatic escalation; account changes stop getting stuck.
**Prerequisites:** S05, S06, S07.

## Part 8.1 — Case state machine

```
Read CLAUDE.md glossary (case states). In api/app/engines/dispute/, implement a case state machine with allowed transitions only, each transition writing a CaseEvent. Deadlines per problem type in a config file (for example supply issues 48 hours, billing 15 working days). Add a deadline checker that moves overdue cases to ESCALATED_GRO, then ESCALATED_OMBUDSMAN after a second deadline, and queues notifications. Tests for every transition and for illegal transitions.
```

## Part 8.2 — Evidence pack and recast proposal

```
Add build_evidence_pack(case_id) returning: reading history with source tags, guard hold reasons, meter details, reconciliation status, the original breakdown and a recomputed breakdown using the household baseline, the proposed recast amount (from the calculator only), and, once S07A is done, the relevant rule citations from the knowledge base (for example meter testing and disconnection notice rules). Add propose_recast(case_id) which sets RECAST_PROPOSED and requires a staff approve action before the bill changes. Expose both through the API.
```

## Part 8.3 — Name change and document check

```
Add a name-change flow: consumer uploads photos of required documents (compressed in the browser to stay under Vercel's 4.5 MB request limit, one photo per request); the deployed app uses the provider's vision capability to extract fields (name, address, document type) and compares them to the request; locally, Tesseract with the Bengali language pack is an optional alternative. Output a checklist with pass, fail or unreadable per document, never an automatic approval. Store only extracted fields and a hash of each file, not the images, and delete uploads after processing.
```

## Part 8.4 — Deposit refund tracker

```
Add a deposit refund tracker: when a name change completes, create a refund record for the old deposit with states requested, approved, paid; deadlines and escalation reuse the case engine. Add GET /api/consumers/{code}/deposits and staff actions to approve and mark paid.
```

## Part 8.5 — Staff API

```
Add a /api/staff router (protected; auth is wired in S12, for now require a header token from AUTH_SECRET): list cases with filters, get case detail with timeline and evidence, transition case, approve recast, approve refund. Every staff action writes AuditLog with the actor. Tests included.
```

## Acceptance checklist

- [ ] Cases cannot skip states; every change is logged
- [ ] Overdue cases escalate automatically
- [ ] Recast amounts come only from the calculator and need staff approval
- [ ] Uploaded documents are not stored

## Session log

_(fill in at the end)_
