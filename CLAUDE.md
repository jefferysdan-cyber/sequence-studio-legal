# Project: Off-season training app for HS athletes (parent pays)

This file hands the work off from a cloud Claude Code session to the founder's Mac. Read it before doing anything.

## What this is

An iOS subscription app.

- **Who uses and pays:** 13–18-year-old school athletes use it; **their parents pay**.
- **What it does:** the athlete picks a sport, a position and the **first day of the season**. The app builds a phased off-season plan counted back to that date, from **coach-written templates**.
- **The weekly loop:**
  - The parent gets a weekly recap.
  - Every 4 weeks there is a Test Day.
  - When the season starts, the plan switches to in-season maintenance.
- **First sport:** football.

## Decisions made (don't relitigate without the founder)

| Topic | Decision | Where |
|---|---|---|
| Pick | B: HS off-season plan, parent pays (founder approved) | `research/06b-pick.md` |
| Price | **$9.99/mo, $59.99/yr, 7-day trial.** This is below Volt ($19.99/mo, $129.99/yr) and every competitor found | `research/07-app-concept.md` |
| Distribution | **Paid micro-influencer marketing** (founder's choice). The founder no longer works at a school, so there is no team channel; never suggest promoting to a school's families | `research/07-app-concept.md` |
| Exercise demos | **No filming. No AI-generated exercise videos** (unsafe form for teens). Prototype with free CC BY-SA 3D animations; buy a one-time licensed pack before launch | `research/08-ai-build-plan.md` |
| AI in the build | Use AI as much as possible, **but every AI output has a named check before it ships** | `research/08-ai-build-plan.md` |
| MVP scope | 5 features: (1) season-date plan builder, (2) workout player, (3) parent view, (4) readiness check + in-season mode, (5) Test Day. No AI chat, no nutrition, no team accounts in the MVP | `research/07-app-concept.md` |
| Compliance | 13+ only (COPPA). General wellness only: no injury, rehab or "safe for growth plates" claims. No ad SDKs, minimal data | `research/06b-pick.md` |

## Working rules (from the founder)

1. **No slop. Always check your work.** Before calling anything done, verify it: build it, run its tests, check that the source says what you claim, and grep for leftovers.
2. **Evidence over opinion.** Every stat, price and quote needs a source link and a date. Anything not verified is labeled **ASSUMPTION**. Never invent numbers, quotes or prices.
3. **Vendor marketing isn't evidence.** Comparison tables written by a vendor (e.g., MoveKit's blog) must be checked on each vendor's own page.
4. **Be brutally honest.** If the data weakens the plan, say so plainly.
5. **Health guardrails.** No diagnosis or treatment features; flag anything that may need FDA, HIPAA, FTC or state-privacy review.
6. Commit after each meaningful unit of work.

## File map

- `research/00-summary.md`: the one-page summary. **Start here.**
- `research/01`–`06`: Round 1 (broad market scan; its pick was rejected for lack of founder fit).
- `research/02b`–`06b`: Round 2 (niches near the founder's background, founder fit weighted 25%).
- `research/07-app-concept.md`: the app concept (MVP, tiers, pricing, paywall, screens, retention, validation).
- `research/08-ai-build-plan.md`: how AI is used to build it, and the check on each piece.

## Founder background

Sports management grad student, football coach (not currently at a school), PT-gym intern, former fitness coach.

## Next steps

1. **Validation before code:**
   - Landing page, a free 2-week plan in exchange for an email, and pre-orders.
   - Traffic comes from a small paid micro-influencer test.
   - Go/kill thresholds are in `research/07-app-concept.md`.
2. **Concierge pilot:** deliver plans by hand to paying families for 8 weeks.
3. **Only if both pass:** build the SwiftUI MVP with Claude Code (this Mac), following `research/08-ai-build-plan.md`.
