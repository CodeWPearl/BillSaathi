# S13 — Quality, security and accessibility

**Goal:** the project survives a technical interviewer clicking around and reading the code.
**Prerequisites:** S11, S12.

## Part 13.1 — End-to-end tests

```
Add Playwright end-to-end tests in web/e2e/ for six demo scenarios: (1) no fridge, no AC, 509 units is held; (2) ₹980 debited-not-credited is auto-credited and disconnection is blocked; (3) a Bengali bill question returns a breakdown card; (4) an estimated reading after waterlogging gets a provisional bill; (5) a name-change case escalates after its deadline (use a time-travel test helper); (6) a rule question in Bengali returns a cited answer, and an unanswerable question returns "not found". Run them against the local stack in CI with a seeded small database.
```

## Part 13.2 — Security review

```
Review the whole repo for security issues and fix them: secrets in code or git history, missing auth on staff and job endpoints, webhook signature and token verification, input validation on every endpoint, file upload limits and type checks, SQL injection risks, CORS, rate limiting on /api/chat, prompt injection in consumer messages and in knowledge-base documents (neither may change system instructions or tool permissions; add a test document containing hostile instructions and prove they are ignored), and logging of personal data. Write findings and fixes to docs/security-review.md.
```

## Part 13.3 — Accessibility and front-end audits

```
Run the web-design-guidelines skill and the vercel-react-best-practices skill on web/, then /impeccable audit. Fix every critical and high finding: contrast, focus states, labels, keyboard traps, image dimensions, layout shift, bundle size, server vs client components. Record before and after Lighthouse scores for /, /chat and /staff/held-bills in docs/quality.md.
```

## Part 13.4 — Back-end robustness

```
Add load-safe defaults: request timeouts, pagination limits, structured JSON logging with request IDs, a global error handler that never leaks stack traces, and health checks that cover the database and the LLM provider. Measure test coverage for api/ and raise engine coverage to 85%+.
```

## Part 13.5 — Privacy, languages and observability

```
(1) Write docs/privacy.md: what personal data the system would hold in a real deployment, why, retention periods, consent, masking of phone numbers in staff views, deletion on request, where data is stored, and how this maps to India's Digital Personal Data Protection Act; keep it factual and note that it is not legal advice. (2) Run the missing-translation test and fix gaps; export every Bengali and Hindi UI string and template to docs/language-review.csv for my native-speaker reviewers, then apply their corrections. (3) Confirm structured logs with request IDs, optional Sentry, and that no personal data appears in logs.
```

## Acceptance checklist

- [ ] Six e2e scenarios pass in CI
- [ ] Security review written; all high issues fixed
- [ ] Lighthouse accessibility 95+ on key pages
- [ ] Engine coverage 85%+
- [ ] Privacy document written; native-speaker corrections applied

## Session log

_(fill in at the end)_
