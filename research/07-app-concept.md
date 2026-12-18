# Phase 7 — App concept: HS off-season athlete plan (parent pays)

_Written 2026-12-18 after the founder approved pick B in [06b-pick.md](06b-pick.md). Prices come from [05b-competitors.md](05b-competitors.md)._

## Value prop

**"A coach-built off-season plan that gets your athlete ready for day one of the season, and shows you, the parent, that it's working."**

**Name ideas.** Trademark and App Store availability are **not checked** (**ASSUMPTION**: check before committing).
1. **Day One**: the first day of the season is the finish line
2. **Offseason Edge**
3. **SeasonReady**
4. **Countdown Athletic**
5. **Preseason Coach**

## Who it's for

| Role | Who | What they want |
|---|---|---|
| **Athlete (user)** | 13–18, plays a school sport. MVP: football. Then baseball and wrestling, where 03b found the most parent posts | Get bigger, faster and stronger before the season; know exactly what to do today |
| **Parent (buyer)** | Has been "throwing money here and there," worries about safety, can't judge programming | Confidence the plan is right and safe, and proof their kid is doing it |
| **Coach (channel)** | The founder plus other HS coaches who refer families | A plan they can recommend without writing 60 individual programs |

## Core loop

```
Set sport + position + season start date
        ↓
App builds a phased plan counted back from that date
(foundation → strength → power/speed → pre-season sharpen)
        ↓
Daily:  open "Today" → do the 30–50 min session → log sets (1–2 taps each)
Weekly: parent gets a Sunday recap (sessions done, PRs, what's next)
Every 4 weeks: Test Day (broad jump, 10-yd sprint, push-ups, etc.) → shareable progress card
        ↓
Season starts → app switches to in-season maintenance (2×/week, lighter)
        ↓
Season ends → new off-season block for next year (or next sport)
```

**Why they come back:**
- **Athlete:** the countdown, a visible streak of sessions each week, Test Day numbers going up.
- **Parent:** the Sunday recap proves the money is working.
- **Both:** the season is a real deadline, so the urgency is built in, not invented.

## MVP: 5 features

| # | Feature | What it does | Why it's in the MVP |
|---|---|---|---|
| 1 | **Season-date plan builder** | Inputs: sport, position group, season start date, days per week (2–5), equipment (full gym / dumbbells / bodyweight), training age. Output: a phased block counted back from the date, built from **coach-written templates** (rules engine, **not** AI-generated workouts) | The core job: "what should my kid do, and is it safe?" Coach-authored templates are the trust wedge against Volt's AI plan |
| 2 | **Today + workout player** | Today's session; each exercise has a short demo video, 2–3 coaching cues, a rest timer and 1-tap set logging. Smart swap if equipment is busy | The habit. 03b A4 complaints: rigid apps, can't pivot home vs gym |
| 3 | **Parent view** | Separate parent login (or link). Weekly recap: sessions done/planned, Test Day results, upcoming phase, a plain-language "why this is safe at 14–15" note for each phase. Read-only | **The paid differentiator.** Volt has no parent layer. Addresses B1 ("is it safe?") and B2 ("no direction") |
| 4 | **Readiness check + in-season mode** | A 10-second check-in (sleep, soreness, practice today?) that swaps a hard day for a lighter one. On the season date, it auto-switches to 2×/week maintenance | Retention through the season start: the #1 churn risk in 06b. Tells the parent it's "smart," not static |
| 5 | **Test Day + progress cards** | Every 4 weeks: simple field tests (broad jump, 10-yd sprint, push-ups, plank; optional 1RM estimate for trained athletes). Before/after charts; shareable card | Proof of outcome for both users. Sharing between teammates is the organic growth loop |

## Later list (not in MVP)

- **Coach form-check add-on:** the athlete uploads a lift video and a real coach replies within 48 h. This is the "human" tier between the app and D1; it is a service, so pilot it during the concierge test first.
- **Team/coach accounts:** a coach assigns the plan to a roster. B2B; the Volt/TeamBuildr space.
- Other sports beyond the first three, girls'-sport-specific variants, multi-sport athletes juggling two seasons.
- Apple Watch, HealthKit export, Android.
- AI chat ("can I swap this?"). Only once the templates are proven, and with guardrails.
- Nutrition guidance. Keep it out for minors at MVP: liability, and it creeps toward health claims.
- Leaderboards across users (privacy review needed for minors).
- Adult "comeback" segment (runner-up A) on the same engine.

## Free vs paid

| | **Free** | **Paid: Season Pass** |
|---|---|---|
| Plan | **"Foundations" block**: bodyweight and dumbbell general athletic training, 3×/week, **unlimited and always free** | **Sport- and position-specific phased plan counted back from your season date**, 2–5×/week, any equipment |
| Test Day + progress cards | ✅ (habit + sharing) | ✅ |
| Season countdown + widget | ✅ | ✅ |
| Logging + history | ✅ | ✅ |
| Parent view + Sunday recap | Invite only: the parent sees that the account exists and the streak | ✅ **full recap, phase explanations, test results** |
| Readiness auto-adjust | — | ✅ |
| In-season maintenance mode | — | ✅ |

**Why the line sits there:**
- Free gives a real, safe, coach-written program, which builds the daily habit and gives the athlete numbers to share.
- What parents actually pay for (03b) is **confidence**: "the right plan for *his sport* before *his season*, and I can see it working."
- So the paid line is **sport-specific + date-counted + parent visibility**. Basic exercise is free everywhere: YouTube, Reddit, Volt's trial.

## Pricing

| Plan | Price | Why |
|---|---|---|
| **Monthly** | **$24.99/mo** | Above Volt's $19.99/mo (no parent layer, no named coach); below Garage Gym Athlete's $29.99 and Peak's $39.99/mo. Short commitments suit a single off-season |
| **Annual** | **$149.99/yr** (≈$12.50/mo, a 50% saving) | Close to Volt's $129.99/yr; covers several off-seasons for multi-sport kids. Under 10% of a year of D1 group training ($179–$299/mo per 05b) |
| **Free trial** | **7 days**, started by the parent | Matches Nonstop and Garage Gym Athlete (7 days). Volt offers a free trial on all plans. Long enough for 3 sessions and one parent recap |

**Price test.** In the Gate 1 pre-sale, compare these against a non-renewing **"Season Pass" at $59 for 12 weeks** (**ASSUMPTION**: parents may prefer a one-time off-season purchase, as test-prep buyers do in 05b-D). If the one-time pass wins by more than 2:1, launch with a non-renewing in-app purchase plus the annual plan.

**Billing to a parent on iOS.** For teens in Apple Family Sharing, **Ask to Buy** routes the purchase to the parent's device. Also offer a "Send to parent" share link that opens the App Store or a web checkout (**ASSUMPTION**: confirm current App Store rules on linking out to web checkout before relying on it).

## Paywall: where and when

1. **Onboarding, free path:** role → sport → position → **season start date** → days/week → equipment.
2. **The plan timeline preview appears.** The athlete sees the whole phased block counted back from the date, but only the Foundations workouts are unlocked.
3. **Day 1 runs free:** the athlete completes the first Foundations session (the aha moment: "this feels like a real coach").
4. **After the first session, a soft paywall appears:** "Unlock your [Football / Lineman] plan for [Aug 4]: 63 days." Buttons: **Ask a parent** (Ask to Buy / share link) or **Maybe later**.
5. **Parent landing:** the parent sees the plan preview, the safety notes and the price, and starts the 7-day trial.
6. **Ongoing, in context:**
   - tapping a locked sport-specific day shows the paywall;
   - the Sunday recap for free users shows the streak plus a locked "full report";
   - after Test Day, "see what your sport plan targets next" appears.
   - Never mid-workout.

## Key iOS screens

1. **Welcome / role:** "I'm the athlete" or "I'm the parent."
2. **Sport & season date:** sport, position group, date picker for the first practice.
3. **Setup:** days per week, equipment, training experience, age (13+ gate).
4. **Plan timeline:** phases as blocks on a horizontal timeline, with the countdown on top.
5. **Paywall / Ask a parent:** the plan preview, the parent value, prices, and the Ask to Buy button.
6. **Today:** the countdown, today's session card, the readiness check, the weekly streak dots.
7. **Workout player:** one exercise per screen; video, cues, set logger, rest timer, swap.
8. **Session complete:** volume summary, PR badges, "x days to [season]."
9. **Test Day:** guided tests with how-to video and entry fields.
10. **Progress:** test charts, session history, shareable progress card.
11. **Parent home:** this week's sessions, the latest test results, the current phase plus "why this is safe," upcoming dates.
12. **Settings / privacy:** linked parent, data export and delete, notification controls.

## Retention hooks

| Hook | Detail |
|---|---|
| **Season countdown** | "47 days to first practice." On Today, in notifications, and in the widget |
| **Weekly streak** (not daily) | Hit your planned sessions per week. Teens have games and school, so a daily streak would punish rest days |
| **Notifications** | Training-day reminder at the athlete's chosen time; Test Day 2 days ahead; phase change ("Strength block starts Monday"); parent **Sunday recap** |
| **Widgets** | Home/Lock Screen: countdown + today's session; parent widget: sessions this week |
| **Test Day** | Every 4 weeks, with a visible before/after; a shareable card (no names or faces by default) |
| **Season handoff** | On the season date, a "Season mode on" moment that keeps paid users in maintenance instead of cancelling |
| **Next-season rollover** | After the season ends, auto-offer the next off-season block, with last year's numbers as the baseline |

## Compliance guardrails (from 06b)

- **13+ only.** Age gate at onboarding; no under-13 accounts (COPPA).
- **General wellness only.** No claims to prevent or treat injury, no "safe for growth plates" medical claims; safety notes describe *coaching practice* (technique first, gradual load), not medical outcomes.
- **Data:** no ad SDKs, no selling or sharing data; minimal profile (first name, age, sport). Teen data is visible only to the linked parent. **ASSUMPTION:** a legal review of state teen-privacy and health-data rules before launch.
- Get your **AD's OK** before promoting to your own school's families (Gate 0).

## Build notes for a solo builder (Claude Code)

**ASSUMPTION:** this is a judgment, not an estimate from code.

- **Stack:** SwiftUI, StoreKit 2 (subscriptions plus a non-renewing pass), WidgetKit, a simple backend for the parent link and recap (Supabase or CloudKit sharing), push notifications.
- **Plan engine:** JSON templates written by the founder (phase × days/week × equipment × sport/position) plus rules for progression and the readiness swap. **No LLM in the MVP.**
- **Content:** about 60–80 exercise demo videos, which the founder films. This is the biggest non-code job.
- **Realistic MVP:** 10–14 weeks for one sport (football) with 3 equipment levels.

## Validation before building (from the 06b gates, made concrete)

| Step | What exactly | "Go" result |
|---|---|---|
| **0. Permission** (week 0) | Talk to your AD; decide whether your own roster is in or out | Written OK, or a plan that excludes your roster |
| **1. Landing page + pre-sale** (weeks 1–3) | A one-page site: the value prop, a sample football timeline, "Get the free 2-week Foundations plan" (email), and a pre-order button. Split traffic between $24.99/mo, $149.99/yr and a $59 one-time Season Pass. Spread it through **≥3 other teams' coaches**, booster or parent groups, and your coaching network | **≥150 parent emails, ≥10 paid pre-orders, ≥2 coaches referring.** Kill or pivot to A if <50 emails or <3 pre-orders |
| **2. Concierge** (weeks 4–12) | Run the paying families on Google Sheets or TrainHeroic plus a hand-written Sunday parent email; you check form once a week | ≥60% of sessions logged; ≥40% of parents "very disappointed" without it; ≥5 referrals; ≤20 min per athlete per week |
| **3. Build the MVP** | Only after Gate 2 passes | After launch: trial → paid ≥15%; month-2 renewal ≥60%; ≥40% stay paid through the season start |
