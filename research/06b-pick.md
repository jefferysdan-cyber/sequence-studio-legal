# Phase 6b — Round 2 pick: go/no-go

_Decided 2026-12-18 from [02b](02b-niches-background.md) through [05b](05b-competitors.md). Round 1's pick is in [06-pick.md](06-pick.md)._

## The pick

**#1 — B: A coach-built off-season plan for HS athletes, billed to the parent.**

| Who | Parent of a 13–18-year-old who plays a school sport and wants to get bigger, faster or stronger before next season. The teen uses the app; the parent pays and can see progress. |
|---|---|
| Pain | "I feel like I have no direction and have just thrown money here and there and everywhere." "Is he too young…? What would be recommended and safe?" "Lots of schools can't afford a weight room or have competent coaches." (03b, B1–B3) |
| Job | A safe, sport-specific off-season plan **counted back from the first day of the season**, which the parent can trust and the teen will follow. |
| Wedge vs incumbents | Sits between **Volt** (≈$130/yr, athlete-only, no parent layer) and **human coaching** (D1 ≈$2K–$3.1K/yr; Tread ≈$7,500/yr parent-reported). A real coach writes the plans. The parent gets a weekly view, and the "why it's safe at 14" explanations are in plain language. |
| Score | **7.29** (04b, Gap re-checked in 05b). #1 in 56% of sensitivity runs and top 3 in 97%. |
| Founder edge | A football coach can reach HS athletes, their parents and other coaches without paid ads. Distribution was α's #1 bear point; here it is the strength. |

**Verdict: 🟡 CONDITIONAL GO.** Validate before writing app code (gates below).

## The skeptic's case against B

1. **Volt already does "sport-specific plan for a teen."** It is CSCS-built, claims 2M+ athletes, has 16,955 ratings and costs $129.99/yr. Its complaints are about logins, rigidity and billing, not programming. "Better programming" is not a wedge. "Parent layer + named coach" might be, but it is unproven.
2. **The prevailing view is that teen lifting needs a human.** Reddit commenters push parents to in-person coaches: "An experienced coach is necessary for that, not internet slop." A pure app competes against that belief. A human in the loop helps, but it doesn't scale and drifts into running a service business.
3. **Two-user problem.** The parent pays and the teen does the work. Retention depends on a 15-year-old's motivation, which the parent can't buy.
4. **Seasonality.** Off-season is the use case. When the season starts, many schools run team lifts, so expect churn at every season start. That makes it a 4–6 month product per sport per year unless it has an in-season mode.
5. **The evidence is thin and baseball-heavy.** B rests on 10 quotes; 5 are from r/Homeplate (baseball) and 2 from r/HighSchoolFB (both from one thread). **Football-parent demand, the founder's home turf, is barely evidenced.** WTP evidence is for humans ($2,400/yr trainers), not for apps.
6. **Founder fit rests on assumptions.** It assumes HS-level coaching and a reachable network (04b ASSUMPTION). Selling to **your own players' families** may be a conflict of interest or need the AD's approval, so the real market is *other* teams' families and other coaches' referrals.
7. **Compliance with minors.**
   - COPPA applies under 13, so the app is 13+ only.
   - Teen data and health-adjacent data raise state privacy rules (**ASSUMPTION**: obligations vary by state; get a legal check before launch).
   - No "safe for growth plates" or injury-prevention claims.
8. **The A–B gap is small** (7.29 vs 7.04), and B wins mainly on WTP (8 vs 6) plus founder fit (9 vs 8). Move WTP by 2 and the order flips.

**Net.** The pain and the willingness to pay are real. The founder's distribution and credibility are real. **Whether parents pay for an *app*, and not a person, is the open question.** Answer it with money before building.

## Go/no-go gates (kill criteria)

| Gate | Test (no app code until Gate 2 passes) | Pass | Kill |
|---|---|---|---|
| **0. Permission** (week 0) | Ask your AD/head coach about promoting to families; decide whether your own roster is in or out | Written OK, or a plan that excludes your own players | Can't market to HS families anywhere you have reach |
| **1. Demand** (weeks 1–3) | One-page landing page plus a free sample 2-week plan for one sport (football first). Spread through your coaching network to **≥3 teams that aren't yours**. Offer a pre-sale: **12-week off-season block at a test price** (**ASSUMPTION**: try $49–$79 one block, or $15/mo, to read WTP between Volt and a trainer) | ≥150 parent emails, **≥10 paid pre-orders**, ≥2 other coaches willing to refer | <50 emails or <3 pre-orders → kill B, test A |
| **2. Concierge** (weeks 4–12) | Deliver the plan by hand (Google Sheets or TrainHeroic) to the paying families: a weekly parent summary and one form-video review per week | ≥60% of prescribed sessions logged; ≥40% of parents "very disappointed" without it (Sean Ellis); ≥5 referrals; your hours per athlete per week ≤20 min | <40% sessions logged, or parents call it "nice but not needed" → kill |
| **3. MVP** (90 days after launch) | iOS app: the plan engine counted back from the season date, teen logging, a parent dashboard, coach check-ins | Trial → paid ≥15%; month-2 renewal ≥60%; **≥40% keep paying through the season start** (in-season maintenance mode) | Season-start churn >70% → it's a one-off product: switch to one-time blocks or stop |

**Hard stop on scope:** no rehab programs, no injury diagnosis, no supplement or nutrition prescriptions for minors.

## Runner-up — A: Ex-athlete league-ready comeback plan (7.04)

- **Why it's #2.**
  - Frequency is higher (n=11 plus 5 injury quotes), usage is year-round-ish, and it's cheaper to build (no minors, no parent account).
  - But WTP is indirect (Hyrox amateurs and Peak's $39.99/mo, not league players), and the "athletic programming" shelf is crowded at $100–$400/yr, with Volt, Peak, HYBRD, Nonstop, Garage Gym Athlete and Mayhem.
- **Why it matters.** **A and B use the same engine**: a sport-specific plan counted back from a season date, with off-season → pre-season → in-season phases. If B passes Gate 1, A can be a second segment on the same code. If B fails Gate 1 on *parents won't pay*, run the same Gate 1 on A (adult league players) before giving up on the engine.
- **A's own kill line:** <3 pre-orders from ≥150 interested league players → the comeback framing doesn't sell.

## Dropped

- **D — Test-day prep (6.51).** The highest intensity and a thin iOS supply, but the market prices it **one-time ($1.99–$139)** and use ends at the test. It doesn't fit the brief's subscription model. It is viable only as a one-time product, maybe as an add-on module later.
- **C — Football self-scout (6.03).** The best founder fit in the project, but it's B2B and desktop-first, Hudl is shipping AI self-scout, and there are 5+ AI entrants in 2026. If the founder enjoys it, sell **tendency reports as a service** to nearby programs. Your installed self-scout skills already do the work. It's not this iOS subscription.
- **δ — Volunteer youth coach (6.84).** Still killed on WTP (Round 1: free tools expected, $13/mo resisted).

## How this compares with Round 1's α

| | α (midlife women's strength) | B (HS off-season, parent pays) |
|---|---|---|
| Market-only score (Round 1 weights, no founder fit) | **7.25** | 6.75 |
| With founder fit at 25% | 6.16 | **7.29** |
| Pain intensity | Higher (8) | 7 |
| WTP evidence | Pays for apps today (LADDER, Evlo) | Pays for *humans* today |
| Competition | 8 entrants in 2026 (gap 4) | Volt (gap 4) |
| Distribution | None (paid ads to a cold audience) | Owned (teams, parents, coaches) |

**Plainly:**
- On market evidence alone, **α is still the stronger market.** Its buyers already pay for apps, and their pain is more intense.
- **B is the better business *for this founder***. It trades a little market strength for distribution and credibility the founder already has. That was α's biggest risk, and the reason the founder rejected it.
- If the founder later finds a credible midlife-women partner (a co-founder or a trainer with that audience), α is worth revisiting.

## Regulatory flags for B

| Area | Applies? | What to do |
|---|---|---|
| FDA general wellness | Yes: fitness and performance only | No claims to treat or prevent injury; no medical language |
| HIPAA | Unlikely: a direct-to-consumer app isn't a covered entity (**ASSUMPTION**: changes if you integrate with school athletic trainers or clinics) | Keep it consumer-only |
| COPPA | Yes, if under-13 users | Gate at 13+; parent owns the account and billing |
| FTC Health Breach Notification Rule / state health-data laws (e.g., WA My Health My Data) | Possibly: workout and body data | No ad SDKs, no data sharing; minimal data; a clear privacy policy |
| School/athletic association rules | Possibly (**ASSUMPTION**: varies by state association and district) | Gate 0: get your AD's OK |

## Questions for the founder before Phase 7

1. What level do you coach (HS varsity, JV, youth), and did you play in HS or college? This confirms or corrects the founder-fit scores.
2. Roughly how many HS athletes, parents and fellow coaches could you reach in a week without ads?
3. Would you spend 8–10 weeks delivering plans by hand (the Gate 2 concierge test) before any app is built?
4. Football-only first, or multi-sport from day one? The evidence is baseball-heavy, but your credibility is in football.
