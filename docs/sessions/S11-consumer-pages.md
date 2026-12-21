# S11 — Consumer pages: chat and bill explanation

**Goal:** the experience a worried consumer sees: ask in their own language, get a clear answer in seconds.
**Prerequisites:** S07, S10.

## Part 11.1 — Chat page

```
Using the Impeccable and frontend-design skills and the BillSaathi tokens, build /chat. Layout: a calm conversation column, suggested starter questions in the selected language ("আমার বিল এত বেশি কেন?", "Has my payment gone through?", "Report a wrong bill"), a composer with text input and a voice-note button (MediaRecorder, Opus in WebM, max 60 seconds, clear recording state, size checked against the 4.5 MB request limit), Cloudflare Turnstile on the first message, and a consumer picker for the demo (synthetic consumer codes). Stream replies from POST /api/chat via SSE and render structured cards inline: BillBreakdownCard, payment status card, case-created card with case number and due date, and citation chips for rule answers (document, section, page; tapping one opens a side sheet with the cited passage and source link). Add a starter question about rules ("Can my power be cut while I dispute a bill?"). Handle loading, errors, rate limits and offline states with helpful copy, not generic errors.
```

## Part 11.2 — Bill explanation page

```
Build /bill/[id]: the bill total with RupeeAmount, status pill, a "why it changed" breakdown from /api/calculator/compare shown as a horizontal bridge from last month's total to this month's (units effect, slab effect, fuel adjustment, arrears, cycle days), a 12-month usage chart (Recharts) with estimated readings visibly marked, and a plain-language explanation from the explainer in the chosen language. If the bill is held, show a reassuring banner explaining it is being verified and no payment is needed yet. Read the dataviz guidance in the frontend skills for chart colours and accessibility.
```

## Part 11.3 — Link Telegram and preferences

```
Add /account (demo): language preference, notification channels (Telegram link with one-time code, email), and appliance profile editor (fans, lights, fridge, AC, TV, geyser with counts and hours). Changing appliances re-runs the appliance ceiling for the latest bill and shows the effect.
```

## Part 11.4 — Polish and responsiveness

```
Run /impeccable critique on /chat, /bill/[id] and /account and fix every issue. Then with Playwright, screenshot each page at 390px and 1440px in Bengali and English, light and dark. Fix overflow, truncation of Bengali text, tap target sizes under 44px, and any colour contrast below WCAG AA. Run /impeccable polish last.
```

## Acceptance checklist

- [ ] Voice note in Bengali produces a Bengali answer with a breakdown card
- [ ] Bill page shows the bridge chart and estimated readings clearly
- [ ] All pages work at 390px width in Bengali
- [ ] No generic error messages anywhere

## Session log

_(fill in at the end)_
