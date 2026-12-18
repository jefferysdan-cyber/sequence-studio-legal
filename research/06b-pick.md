# Phase 6b — Round 2 pick: go/no-go

_Decided 2026-12-18 from [02b](02b-niches-background.md) through [05b](05b-competitors.md). Revised the same day after the founder's decisions: price $9.99/mo or $59.99/yr (monthly later raised to $14.99, also 2026-12-18); channel = paid micro-influencers (the founder no longer coaches at a school). Round 1's pick is in [06-pick.md](06-pick.md)._

## The pick

**#1 — B: A coach-built off-season plan for HS athletes, billed to the parent.**

| Who | Parent of a 13–18-year-old who plays a school sport and wants to get bigger, faster or stronger before next season. The teen uses the app; the parent pays and can see progress. |
|---|---|
| Pain | "I feel like I have no direction and have just thrown money here and there and everywhere." "Is he too young…? What would be recommended and safe?" "Lots of schools can't afford a weight room or have competent coaches." (03b, B1–B3) |
| Job | A safe, sport-specific off-season plan **counted back from the first day of the season**, which the parent can trust and the teen will follow. |
| Wedge vs incumbents | Sits between **Volt** (≈$130/yr, athlete-only, no parent layer) and **human coaching** (D1 ≈$2K–$3.1K/yr; Tread ≈$7,500/yr parent-reported). A real coach writes the plans. The parent gets a weekly view, and the "why it's safe at 14" explanations are in plain language. |
| Score | **7.29** at pick time (04b). **Revised: 6.87–6.96**, because "can reach them" drops with no team channel ([04b addendum](04b-scoring.md#addendum-2026-12-18-no-team-channel)). That **ties A (7.04)** within the noise; the founder chose B. |
| Founder edge | Knows the buyer and has credibility ("a football coach wrote this"). **Not** distribution any more: reach is bought from micro-creators, as it would be for α. |

**Verdict: 🟡 CONDITIONAL GO.** Validate before writing app code (gates below).

## The skeptic's case against B

1. **Volt already does "sport-specific plan for a teen."** It is CSCS-built, claims 2M+ athletes, has 16,955 ratings and costs $129.99/yr. Its complaints are about logins, rigidity and billing, not programming. "Better programming" is not a wedge. "Parent layer + named coach" might be, but it is unproven.
2. **The prevailing view is that teen lifting needs a human.** Reddit commenters push parents to in-person coaches: "An experienced coach is necessary for that, not internet slop." A pure app competes against that belief. A human in the loop helps, but it doesn't scale and drifts into running a service business.
3. **Two-user problem.** The parent pays and the teen does the work. Retention depends on a 15-year-old's motivation, which the parent can't buy.
4. **Seasonality.** Off-season is the use case. When the season starts, many schools run team lifts, so expect churn at every season start. That makes it a 4–6 month product per sport per year unless it has an in-season mode.
5. **The evidence is thin and baseball-heavy.** B rests on 10 quotes; 5 are from r/Homeplate (baseball) and 2 from r/HighSchoolFB (both from one thread). **Football-parent demand, the founder's home turf, is barely evidenced.** WTP evidence is for humans ($2,400/yr trainers), not for apps.
6. **No free channel.**
   - The founder no longer coaches at a school, so every parent is reached through paid creators.
   - At $14.99/$59.99, a paying parent nets ≈$51 in year 1 (**ASSUMPTION** lifetime; see [07](07-app-concept.md#influencer-economics-paid-micro-creators)). So a $250 creator post must bring in ≥5 payers to break even.
   - Low price plus paid acquisition is the tightest combination in this project.
7. **Compliance with minors.**
   - COPPA applies under 13, so the app is 13+ only.
   - Teen data and health-adjacent data raise state privacy rules (**ASSUMPTION**: obligations vary by state; get a legal check before launch).
   - No "safe for growth plates" or injury-prevention claims.
8. **A and B are now tied** (A 7.04 vs B 6.87–6.96 after the reach change). The order flips on a 1-point move in almost any score. The choice of B rests on the founder's preference, which is a legitimate tiebreaker but not evidence.

**Net.** The pain and the willingness to pay are real. The founder's credibility with the buyer is real; distribution is now paid, and at $14.99/$59.99 the margin for paid reach is still thin. **Whether parents pay for an *app*, and not a person, is the open question.** Answer it with money before building.

## Go/no-go gates (kill criteria)

| Gate | Test (no app code until Gate 2 passes) | Pass | Kill |
|---|---|---|---|
| **1. Demand** (weeks 1–3) | One-page landing page plus a free sample 2-week plan (football first). **$1,500 of paid micro-creator posts** (**ASSUMPTION** budget: about six disclosed TikToks or Reels at ~$250, the [Kolect](https://www.kolect.ai/guides/influencer-rates) fitness-TikTok median). Pre-sale: **"Founding family" first year at $59.99**, refundable if the app doesn't ship. Per-creator links | **≥30 paid pre-orders** (≤$50 each, about a year-1 annual payer's net) and ≥150 parent emails. 15–29 pre-orders: retest once with ≤$1,000 | <15 pre-orders or <50 emails → stop B; decide then (founder, 2026-12-18); runner-up A is the documented option |
| **2. Concierge** (weeks 4–12) | Deliver the plan by hand (Google Sheets or TrainHeroic) to the paying families: a weekly parent summary and one form-video review per week | ≥60% of prescribed sessions logged; ≥40% of parents "very disappointed" without it (Sean Ellis); ≥5 referrals; your hours per athlete per week ≤20 min; ≥50% would keep paying after the season starts | <40% sessions logged, or parents call it "nice but not needed" → kill |
| **3. MVP** (90 days after launch) | iOS app: the plan engine counted back from the season date, teen logging, a parent dashboard, coach check-ins | Trial → paid ≥15%; month-2 renewal ≥60%; **≥40% keep paying through the season start** (in-season maintenance mode) | Season-start churn >70% → it's a one-off product: switch to one-time blocks or stop |

**Hard stop on scope:** no rehab programs, no injury diagnosis, no supplement or nutrition prescriptions for minors.

## Runner-up — A: Ex-athlete league-ready comeback plan (7.04)

- **Why it's #2.**
  - Frequency is higher (n=11 plus 5 injury quotes), usage is year-round-ish, and it's cheaper to build (no minors, no parent account).
  - But WTP is indirect (Hyrox amateurs and Peak's $39.99/mo, not league players), and the "athletic programming" shelf is crowded at $100–$400/yr, with Volt, Peak, HYBRD, Nonstop, Garage Gym Athlete and Mayhem.
- **Why it matters.** **A and B use the same engine**: a sport-specific plan counted back from a season date, with off-season → pre-season → in-season phases. If B passes Gate 1, A can be a second segment on the same code. If B fails Gate 1 on *parents won't pay*, run the same Gate 1 on A (adult league players) before giving up on the engine.
- **A's own kill line:** the same $1,500 paid-creator test aimed at adult league players; <15 pre-orders → the comeback framing doesn't sell.
- **A's reach is also paid.** Its "can reach them" score (7: gym floor, league) was not lowered in the 04b addendum. If the founder no longer works at the PT gym either, A drops too, by about the same amount as B.

## Dropped

- **D — Test-day prep (6.51).** The highest intensity and a thin iOS supply, but the market prices it **one-time ($1.99–$139)** and use ends at the test. It doesn't fit the brief's subscription model. It is viable only as a one-time product, maybe as an add-on module later.
- **C — Football self-scout (6.03).** The best founder fit in the project, but it's B2B and desktop-first, Hudl is shipping AI self-scout, and there are 5+ AI entrants in 2026. If the founder enjoys it, sell **tendency reports as a service** to nearby programs. Your installed self-scout skills already do the work. It's not this iOS subscription.
- **δ — Volunteer youth coach (6.84).** Still killed on WTP (Round 1: free tools expected, $13/mo resisted).

## How this compares with Round 1's α

| | α (midlife women's strength) | B (HS off-season, parent pays) |
|---|---|---|
| Market-only score (Round 1 weights, no founder fit) | **7.25** | 6.75 |
| With founder fit at 25% | 6.16 | **7.29** at pick time; **6.87–6.96** with no team channel |
| Pain intensity | Higher (8) | 7 |
| WTP evidence | Pays for apps today (LADDER, Evlo) | Pays for *humans* today |
| Competition | 8 entrants in 2026 (gap 4) | Volt (gap 4) |
| Distribution | Paid (ads or creators) | **Also paid now** (micro-creators). B's edge is credibility with the buyer, not reach |

**Plainly:**
- On market evidence alone, **α is still the stronger market.** Its buyers already pay for apps, and their pain is more intense.
- **B is the better fit *for this founder*.** It trades some market strength for buyer knowledge and credibility. With the team channel gone, B no longer has a distribution edge over α; both need paid reach. The founder's own feel for the market is the main remaining reason, and it is the reason the founder rejected α.
- If the founder later finds a credible midlife-women partner (a co-founder or a trainer with that audience), α is worth revisiting.

## Regulatory flags for B

| Area | Applies? | What to do |
|---|---|---|
| FDA general wellness | Yes: fitness and performance only | No claims to treat or prevent injury; no medical language |
| HIPAA | Unlikely: a direct-to-consumer app isn't a covered entity (**ASSUMPTION**: changes if you integrate with school athletic trainers or clinics) | Keep it consumer-only |
| COPPA | Yes, if under-13 users | Gate at 13+; parent owns the account and billing |
| FTC Health Breach Notification Rule / state health-data laws (e.g., WA My Health My Data) | Possibly: workout and body data | No ad SDKs, no data sharing; minimal data; a clear privacy policy |
| FTC Endorsement Guides (16 CFR Part 255) | Yes: paid creator posts | Every paid post discloses the connection clearly, in the video itself ([16 CFR 255.5](https://www.ecfr.gov/current/title-16/section-255.5)); no injury or safety claims in creator scripts |

## Questions for the founder before Phase 7

1. What level do you coach (HS varsity, JV, youth), and did you play in HS or college? This confirms or corrects the founder-fit scores.
2. Have you hired creators before, and do you know any HS football or speed creators by name? Pick 10–15 to shortlist for Gate 1.
3. Would you spend 8–10 weeks delivering plans by hand (the Gate 2 concierge test) before any app is built?
4. Football-only first, or multi-sport from day one? The evidence is baseball-heavy, but your credibility is in football.
