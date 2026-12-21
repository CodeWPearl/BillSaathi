# S09 — Channels: Telegram, WhatsApp and email

**Goal:** consumers can use BillSaathi where they already are, and get notified by email.
**Prerequisites:** S07, S08. Keys from S00.

## Part 9.1 — Notification service

```
Read CLAUDE.md. Create api/app/channels/notify.py with a single notify(consumer, event_type, payload) that picks the consumer's channels (Telegram, WhatsApp, email) and language, renders a template, and records delivery in AuditLog. Proactive events (bill_held, case_escalated, high_bill_warning and so on) go to Telegram and email; WhatsApp is used only to reply within 24 hours of the consumer's last message (CLAUDE.md WhatsApp rule). Event types: bill_held, bill_issued, payment_credited, duplicate_found, case_opened, case_updated, case_escalated, refund_update, high_bill_warning, bill_not_received. Templates in Bengali, Hindi and English, short and calm, no blame language. Use a queue table so failures can be retried.
```

## Part 9.2 — Telegram bot (webhook)

```
Implement a Telegram bot in webhook mode: POST /api/channels/telegram/webhook verifies Telegram's secret token header, ignores any update_id already stored in ProcessedMessage, replies quickly, passes text and voice notes to /api/chat logic, and replies with text plus inline buttons (View bill, Payment status, Track case). Add a /link command that links a chat to a synthetic consumer code using a one-time code shown in the web app. Add a script to register and delete the webhook URL. For local testing, document using a free tunnel or polling mode behind a DEV flag.
```

## Part 9.3 — WhatsApp test number (webhook)

```
Implement WhatsApp Cloud API support: GET /api/channels/whatsapp/webhook for verification with WHATSAPP_VERIFY_TOKEN, POST for incoming messages (text and audio), ignoring message IDs already stored in ProcessedMessage and allowing free-form replies only within the 24-hour window, replies through the Graph API using WHATSAPP_TOKEN and WHATSAPP_PHONE_ID. Respect that the test number only messages registered recipients. Reuse the same chat logic as Telegram. Tests with recorded payload fixtures.
```

## Part 9.4 — Email notifications

```
Implement an email sender with two backends selected by env: Resend (RESEND_API_KEY) or SMTP (SMTP_USER, SMTP_PASSWORD, for a Gmail app password). Build clean, responsive HTML email templates in Bengali and English for bill_held, payment_credited, case_updated and a weekly manager digest (held bills, cases escalated, complaints avoided). Plain-text fallback for every email. Use only synthetic recipient addresses you control during testing. Add a dry-run mode that writes emails to a local folder instead of sending.
```

## Part 9.5 — Spoken replies (optional)

```
For older users, add an optional "Listen" button on chat replies and an option to receive Telegram replies as voice notes. First research which free text-to-speech options exist today for Bengali and Hindi without a credit card (for example the browser's built-in speech synthesis on the web, or a free API tier), tell me the options and limits, and implement only after I choose. If nothing free and reliable exists, skip this part and note it.
```

## Acceptance checklist

- [ ] Telegram bot answers text and voice in Bengali
- [ ] WhatsApp test number works for registered numbers
- [ ] Emails render well in light and dark email clients; dry-run works
- [ ] Every notification is logged and retryable

## Session log

_(fill in at the end)_
