# Project: Off-season training app for HS athletes (parent pays)

This file hands the work off from a cloud Claude Code session to the founder's Mac. Read it before doing anything.

## What this is

An iOS subscription app, with the parent side on the web (works on Android phones too).

- **Who uses and pays:** 13–18-year-old school athletes use it; **their parents pay**.
- **What it does:** the athlete picks a **sport first** (any sport), then a position, then the **first day of the season**. The app builds a phased off-season plan counted back to that date, from **coach-written sessions** assembled by a rules engine.
- **Football focus:** football positions map to three groups: **Skill, Big Skill, Lineman** (Skill: WR, RB, CB, S, K/P. Big Skill: TE, LB, FB, QB, DE. Lineman: OL, DL. Founder-approved 2026-12-18). Other sports get a general athletic plan until their own templates exist; never market it as sport-specific.
- **The weekly loop:**
  - The parent gets a weekly recap.
  - Every 4 weeks there is a Test Day.
  - When the season starts, the plan switches to in-season maintenance.
- **First sport:** football.

## Decisions made (don't relitigate without the founder)

| Topic | Decision | Where |
|---|---|---|
| Pick | B: HS off-season plan, parent pays (founder approved) | `research/06b-pick.md` |
| Price | **$14.99/mo, $59.99/yr, 7-day trial** (founder decision 2026-12-18, changed from $9.99/mo). 25% below Volt monthly ($19.99) and 54% below its annual ($129.99). Not below TrainHeroic's $4.99/mo logger; ties HYBRD's lowest monthly ($14.99) and its $59.99 discount annual. After Apple's 15%, the founder keeps $12.74 or $50.99; four months of monthly ≈ one annual, so year-1 net ≈ $51 per payer | `research/07-app-concept.md` |
| Distribution | **Paid micro-influencer marketing** (founder's choice). The founder no longer works at a school, so there is no team channel; never suggest promoting to a school's families. Break-even ≈ $51 per paying parent (ASSUMPTION lifetime). Every paid post carries an FTC disclosure | `research/07-app-concept.md` |
| Exercise demos | **No studio filming. No AI-generated exercise videos** (unsafe form for teens). Prototype with CrossFitOS (free, CC BY-SA, credit); launch with MoveKit Complete ($399). The libraries cover 61 of 78 draft football moves; for the 17 gaps (mostly speed and agility), use diagrams, swaps, or **clips the founder films himself** (adults only, no school marks, a second qualified coach reviews each; AI may trim or stabilize but never alter the movement) | `research/08-ai-build-plan.md`, `research/08a-exercise-coverage.md` |
| AI in the build | Use AI as much as possible, **but every AI output has a named check before it ships** | `research/08-ai-build-plan.md` |
| MVP scope | 5 features: (1) season-date plan builder, (2) workout player, (3) parent view (web page), (4) readiness check + in-season mode, (5) Test Day. No AI chat, no nutrition, no team accounts in the MVP | `research/07-app-concept.md` |
| Platforms | **iPhone athlete app (SwiftUI) + web parent view and web checkout.** 87% of US teens own an iPhone (Piper Sandler, Fall 2025). US apps may link to web checkout (Apple Guideline 3.1.1(a)), but keep in-app purchase too (3.1.3(b)). Android athlete app only if Gate 1 data shows demand | `research/09-founder-answers.md` |
| Liability | The LLC exists; **insurance and lawyer-drafted terms + parent acceptance must be in place before Gate 1** (the free plan is training material). A parent's waiver may not bind a minor's claim in many states: collect it, don't rely on it | `research/09-founder-answers.md` |
| Compliance | 13+ only (COPPA). General wellness only: no injury, rehab or "safe" claims. **No 1RM or max testing** (NSCA 2009). No ad SDKs, minimal data. Plans must pass the youth-rules validator (V1–V10) | `research/06b-pick.md`, `research/08-ai-build-plan.md` |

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
- `research/08-ai-build-plan.md`: how AI is used to build it, the check on each piece, the youth-rules validator, the exercise-demo vendors.
- `research/08a-exercise-coverage.md`: the 78-move draft football list vs. the two animation libraries.
- `research/09-founder-answers.md`: the founder's answers (credibility, liability, time, creator lead, iOS vs Android, sport-first scope, founder filming) and the open decisions.
- `research/scripts/score2b.py`: reruns the Round 2 scores with B's reach lowered (A and B tie).

## Founder background

- **Former D1 FBS college football coach at Temple University** (not currently at a school). In any copy, state title and years exactly; no Temple logos or implied endorsement.
- **Not certified.** No US law requires a certification for this (no trainer license exists; never use the licensed title "athletic trainer"). Still recommended for trust and insurance: take the CSCS ($340 member / $475 non-member) or pay a CSCS to co-sign the templates and review filmed clips.
- Sports management grad student, PT-gym intern, former fitness coach.
- Runs the business through an LLC (Jefferys Ventures LLC). Pursuing his own business: **about 10 hours a week** for this, so his review time is the bottleneck. A summer 2027 launch is fine.
- Creator lead: a former Temple player with about 175K Instagram followers (mid-tier; see `research/09-founder-answers.md`).

## Next steps

0. **Before Gate 1:** bind liability insurance (get a broker's written answer on whether it covers a subscription app), and get lawyer-drafted terms, a parent acceptance and a privacy policy.
1. **Validation before code:**
   - Landing page, a free 2-week plan in exchange for an email, and pre-orders.
   - Traffic: $1,500 of disclosed posts from about six micro-creators (ASSUMPTION budget). The 175K lead can be one of them, ideally on a fee-plus-per-pre-order deal.
   - The landing page logs device OS (no personal data) to decide on Android later.
   - Go: ≥30 paid $59.99 pre-orders and ≥150 parent emails. Retest once at 15–29 pre-orders. Below that, stop and review with the founder; he decides then (runner-up A is the documented option, not a commitment).
   - Full thresholds are in `research/07-app-concept.md`.
   - Note: A and B now score as a tie (`research/04b-scoring.md` addendum); the founder chose B.
2. **Concierge pilot:** deliver plans by hand to paying families for 8 weeks, **capped at 15 athletes** (≈5 h/week).
3. **Only if both pass:** build the SwiftUI MVP with Claude Code (this Mac), following `research/08-ai-build-plan.md`.
