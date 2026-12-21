# S07 — LLM layer: providers, intake and explainer

**Goal:** understand any message in Bengali, Hindi, English or mixed script, and explain any bill in plain language, without ever inventing numbers.
**Prerequisites:** S03, S04, S05, S06.

## Part 7.1 — Provider interface

```
Read CLAUDE.md rules 1 and 4. In api/app/llm/, create an LLMProvider protocol with generate(messages, tools, response_schema) and transcribe(audio_bytes, language_hint). Read model names from settings (GEMINI_MODEL, MISTRAL_MODEL, OLLAMA_MODEL). Implement GeminiProvider (default), MistralProvider (fallback) and OllamaProvider (optional, local only; skip gracefully if Ollama is not running). Select with LLM_PROVIDER. Add automatic fallback from Gemini to Mistral on rate-limit or server errors, retries with backoff, timeouts, and a response cache keyed by prompt hash for demo stability. Never log full prompts containing consumer details at info level. Add tests using a fake provider.
```

## Part 7.2 — Smart Intake classifier

```
Create intake.classify(message, channel, attachments) returning a structured IntakeResult: problem_type (one of 14 or other), language, consumer_code if present, month, amount, urgency (safety words like sparking, wire, water raise urgency), and a confidence score. Use structured output against a Pydantic schema. Add duplicate detection: same consumer and problem type within 72 hours across channels merges into the existing Case. Voice notes go through provider.transcribe first.
```

## Part 7.3 — Bill Explainer with tool calling

```
Create explainer.explain_bill(consumer_code, bill_id, language) using tool calling. Tools: get_consumer_view, get_bill_breakdown, compare_with_previous (wraps compare_bills), get_payment_status. The LLM may only state numbers that appear in tool results. After generation, run a guardrail that extracts every number from the answer and checks each appears in the tool results; if any does not, regenerate once, then fall back to a template-based explanation built directly from the breakdown. Support Bengali, Hindi and English, short and friendly, maximum 120 words plus a line-item card payload for the UI.
```

## Part 7.3A — Prepaid smart-meter explanations (optional)

```
If S04 part 4.2A was done: add explain_deduction(consumer_code, day, language) that answers "Why was this amount deducted today?" from PrepaidDeduction and the calculator only (units used, rate, share of fixed charge), and flags injected anomalies (double deduction, deduction with zero use) as a held item for staff. Same number guardrail as the Bill Explainer.
```

## Part 7.4 — Conversation endpoint

```
Add POST /api/chat that accepts {message or audio, consumer_code optional, language optional, session_id} and returns a streamed response (Server-Sent Events) with: detected intent, the reply text, and optional structured cards (bill breakdown, payment status, case created). Route intents: bill explanation, payment status, complaint registration (creates a Case), forecast, general help. Add rate limiting per session and per IP using the RateLimit table (never in memory), verify Cloudflare Turnstile tokens on the first message of a web session, and enforce the daily LLM budget from LlmUsage: when it is reached, answer from the response cache or the template-based explanation and say that full answers resume tomorrow. Tests with the fake provider.
```

## Part 7.5 — Evaluation

```
Create eval/intake_eval.py (accuracy and per-class F1 on the 300 held-out complaints, by language style) and eval/explainer_eval.py (100 generated bill questions; checks: every number traceable to tool output, language matches request, length limit). Run both with Gemini and, if available, Mistral and Ollama; save a comparison table to eval/results/llm.json and a markdown summary.
```

## Acceptance checklist

- [ ] Gemini works; Mistral fallback works; Ollama optional
- [ ] Number guardrail blocks any invented amount
- [ ] "Bill keno beshi?" voice note answered in Bengali with a rupee breakdown
- [ ] Evaluation numbers saved per provider

## Session log

_(fill in at the end)_
