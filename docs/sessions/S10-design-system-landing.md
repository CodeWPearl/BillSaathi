# S10 — Design system and landing page

**Goal:** a premium, distinctive visual identity that does not look AI-generated, and a landing page that sets the standard for every other page.
**Prerequisites:** S01 web skeleton. Impeccable, frontend-design, shadcn MCP and Playwright MCP installed (S00).

## Design brief (give this to every UI prompt)

- **Product feeling:** calm authority. A trustworthy public-service tool that respects people who are worried about money. Quiet confidence, not startup hype.
- **Audience:** Kolkata households (many older, many reading Bengali first) and utility staff working long shifts.
- **Direction to explore:** deep ink navy and warm off-white paper as the base, one electric amber accent used sparingly for state and action, generous whitespace, strong typographic hierarchy. Treat these as a starting point for Impeccable, not fixed values.
- **Type:** a distinctive display face for headings, a highly readable text face, and Noto Sans Bengali or Hind Siliguri for Bengali with matching weights and line height tuned for Bengali script.
- **Motion:** subtle and purposeful (numbers counting up, cards settling in), always respecting reduced-motion settings.
- **Never:** purple or blue gradients, glassmorphism, emoji icons, robot or sparkle "AI" imagery, identical card grids, stock photos, CESC's logo or colours.

## Part 10.1 — Teach Impeccable the project

```
/teach-impeccable
Project: BillSaathi, an independent prototype that catches wrong electricity bills before they are sent, fixes payment mismatches and explains bills in Bengali, Hindi and English. Audiences: worried Kolkata households and utility staff. Read docs/sessions/S10-design-system-landing.md "Design brief" and CLAUDE.md rule 9, and save this as the project's design context.
```

## Part 10.2 — Design tokens and theme

```
Using the Impeccable and frontend-design skills, propose three distinct visual directions for BillSaathi that follow the design brief in docs/sessions/S10-design-system-landing.md. For each: palette with contrast ratios, type pairing including Bengali, spacing scale, radius, shadow and motion principles, and a one-paragraph rationale. Do not write code yet. I will choose one.
```

Then: `Implement direction <N> as Tailwind theme tokens and CSS variables for light and dark mode in web/, configure next/font for the chosen fonts including Bengali, and set up shadcn/ui to use these tokens. Build a /design page (dev only) showing colours, type scale in English and Bengali, buttons, inputs, cards, badges and a sample bill breakdown card.`

## Part 10.3 — Core components

```
Using the shadcn MCP, add only the components we need: button, input, textarea, card, badge, dialog, sheet, tabs, table, dropdown-menu, toast, skeleton, avatar, tooltip. Restyle them to the BillSaathi tokens so they no longer look like default shadcn. Build custom components: RupeeAmount (Indian digit grouping, tabular numbers), BillBreakdownCard (line items with bar showing each component's share), StatusPill (held, issued, paid, escalated), LanguageSwitcher (বাংলা / हिन्दी / English), and AppShell for staff pages.
```

## Part 10.4 — Landing page

```
Using the Impeccable and frontend-design skills, build the landing page at / . Sections: a headline that states the outcome ("Wrong bills stopped before they reach you" with a Bengali line), a live-looking demo strip showing the "no fridge, no AC, 509 units" case being held, how it works in three steps, the measured results from eval/results (read the JSON at build time; show "pending" if missing), a section for utility teams, and the footer disclaimer. Bengali and English toggle. Mobile first. Then run /impeccable critique and fix every issue it raises.
```

## Part 10.5 — Visual check

```
Start the dev server. With Playwright, screenshot / at 390px, 768px and 1440px widths in light and dark mode. Review the screenshots against the design brief and fix anything that looks generic, cramped or misaligned. Then run /impeccable polish and screenshot again. Save final screenshots to docs/screenshots/.
```

## Acceptance checklist

- [ ] One chosen direction implemented as tokens, light and dark
- [ ] Bengali text looks as polished as English
- [ ] Landing page passes /impeccable critique with no major issues
- [ ] Screenshots saved at three widths

## Session log

_(fill in at the end)_
