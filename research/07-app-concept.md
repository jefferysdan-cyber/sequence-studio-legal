# Phase 7 — App concept: HS off-season athlete plan (parent pays)

_Written 2026-12-18 after the founder approved pick B in [06b-pick.md](06b-pick.md). Revised the same day for the founder's decisions: $14.99/$59.99 pricing (changed from $9.99/mo on 2026-12-18), paid micro-influencers as the channel, no studio filming. Revised again for the founder's answers in [09](09-founder-answers.md): sport-first onboarding with three football position groups, a web parent view, founder-filmed gap drills, and a capped concierge pilot. Competitor prices come from [05b-competitors.md](05b-competitors.md)._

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
| **Athlete (user)** | 13–18, plays a school sport. **Any athlete can sign up (sport is asked first); the MVP's sport-specific plans are football only**, in three position groups: Skill, Big Skill, Lineman. Other sports get a general athletic plan until their templates exist. Next sports: baseball and wrestling, where 03b found the most parent posts | Get bigger, faster and stronger before the season; know exactly what to do today |
| **Parent (buyer)** | Has been "throwing money here and there," worries about safety, can't judge programming | Confidence the plan is right and safe, and proof their kid is doing it |
| **Creators (channel)** | Paid micro-influencers (10K–100K followers) who post HS football training and speed content | A product their audience thanks them for, and a fee. The founder is the named coach behind the plans |

## Core loop

```
Set sport → position (football: Skill / Big Skill / Lineman) → season start date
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
| 1 | **Season-date plan builder** | Inputs: sport (asked first), position → position group (football: Skill, Big Skill, Lineman; other sports: general athletic plan), season start date, days per week (2–5), equipment (full gym / dumbbells / bodyweight), training age. Output: a phased block counted back from the date, built from **coach-written sessions** that a rules engine assembles into 48 plan variants (**not** AI-generated workouts; see [09](09-founder-answers.md#6-scope-sport-first-football-focus-three-position-groups)) | The core job: "what should my kid do, and is it safe?" Coach-authored templates are the trust wedge against Volt's AI plan |
| 2 | **Today + workout player** | Today's session; each exercise has a looping 3D demo animation from a licensed library, or a short "Coach drill" clip the founder filmed for football drills the libraries miss (see [08](08-ai-build-plan.md)), 2–3 coaching cues, a rest timer and 1-tap set logging. Smart swap if equipment is busy | The habit. 03b A4 complaints: rigid apps, can't pivot home vs gym |
| 3 | **Parent view** | A **web page** reached by a private link, so it works on any phone, Android included ([09](09-founder-answers.md#5-ios-and-android-how-hard-is-it)); no app install needed. Weekly recap: sessions done/planned, Test Day results, upcoming phase, and a plain-language note on how each phase follows published youth training guidelines (NSCA 2009). Read-only. No safety or injury claims | **The paid differentiator.** Volt has no parent layer. Addresses B1 ("is it safe?") and B2 ("no direction") |
| 4 | **Readiness check + in-season mode** | A 10-second check-in (sleep, soreness, practice today?) that swaps a hard day for a lighter one. On the season date, it auto-switches to 2×/week maintenance | Retention through the season start: the #1 churn risk in 06b. Tells the parent it's "smart," not static |
| 5 | **Test Day + progress cards** | Every 4 weeks: simple field tests (broad jump, 10-yd sprint, push-ups, plank). **No 1RM or max-out tests:** the NSCA says unsupervised 1RM testing should not be done by children or adolescents "under any circumstances" ([NSCA 2009](https://www.nsca.com/globalassets/about/position-statements/position_stand_youth_resistance_training---2009.pdf)), and an app can't supervise. Before/after charts; shareable card | Proof of outcome for both users. Sharing between teammates is the organic growth loop |

## Later list (not in MVP)

- **Coach form-check add-on:** the athlete uploads a lift video and a real coach replies within 48 h. This is the "human" tier between the app and D1; it is a service, so pilot it during the concierge test first.
- **Team/coach accounts:** a coach assigns the plan to their team. B2B; the Volt/TeamBuildr space.
- Girls'-sport-specific variants, multi-sport athletes juggling two seasons.
- Apple Watch, HealthKit export.
- **An Android athlete app.** The parent side is already on the web. Decide with Gate 1 data: if more than 20% of pre-orders come from families whose athlete uses Android (**ASSUMPTION** threshold), pick a cross-platform framework before the build ([09](09-founder-answers.md#5-ios-and-android-how-hard-is-it)).
- Sport-specific plans for sports beyond football (the general athletic plan covers them until then).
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
- Free gives a real coach-written program built to youth training guidelines, which builds the daily habit and gives the athlete numbers to share.
- What parents actually pay for (03b) is **confidence**: "the right plan for *his sport* before *his season*, and I can see it working."
- So the paid line is **sport-specific + date-counted + parent visibility**. Basic exercise is free everywhere: YouTube, Reddit, Volt's trial.

## Pricing

_Founder decision, 2026-12-18: price below Volt and the other programmed-plan apps. Changed the same day from $9.99/mo to **$14.99/mo**; the annual price stays $59.99._

| Plan | Price | Apple's cut | Founder keeps (per payment) |
|---|---|---|---|
| **Monthly** | **$14.99/mo** | 15% | **$12.74** |
| **Annual** | **$59.99/yr** (≈$5.00/mo; 67% less than 12 × monthly) | 15% | **$50.99** |
| **Free trial** | **7 days**, started by the parent | — | — |

**Apple's cut.** It is 15% under the App Store Small Business Program, which covers developers with up to $1M in proceeds in the prior calendar year, and new developers ([Apple](https://developer.apple.com/app-store/small-business-program/), checked 2026-12-18). The "keeps" column is before taxes and Apple's "certain taxes and adjustments."

**How it compares** (all prices from [05b](05b-competitors.md), App Store listings crawled 2026-12):

| App | Monthly | Annual | vs. us |
|---|---|---|---|
| **This app** | **$14.99** | **$59.99** | — |
| Volt (main incumbent) | $19.99 | $129.99 | 25% less per month and 54% less per year |
| Nonstop | $19.99 | $99.99 | Cheaper |
| HYBRD | $14.99–$19.99 | $79.99–$119.99 (a "Secret Discount" annual at $59.99) **Ties** its lowest monthly tier and its discount annual; cheaper than its headline annual |
| Garage Gym Athlete | $29.99 | $199.99 | Cheaper |
| Peak Strength | $39.99 | $299–$399.99 | Cheaper |
| D1 Training (in person) | $179–$299 | — | A different product (a human coach) |

**Where "cheaper than every competitor" is not quite true:**
- **TrainHeroic Athlete Pro is $4.99/mo or $29.99/yr.** But it is a logging app; coach programs cost extra ($29.99 each on its marketplace).
- **Volt's App Store page also lists $9.99 items** ("Sport Performance Training" $9.99/$19.99/$64.99). Their periods aren't shown; they look like legacy or regional tiers. Volt's main plan is still $19.99/mo or $129.99/yr.
- **HYBRD's lowest monthly tier is also $14.99.** Our monthly price ties it; it doesn't beat it.
- **We're the cheapest *sport-specific, coach-written* plan with a parent view that we found**, and the annual plan is less than half of Volt's. That's the accurate claim for the landing page.

**Why $14.99 and not $9.99** (changed 2026-12-18):
- At $14.99, four months of monthly nets **$50.96**, almost exactly the annual's **$50.99**. So year-1 net per payer is about **$51 whatever the monthly/annual mix**, and the break-even no longer rests on the plan-mix **ASSUMPTION**. (Monthly payers who stay fewer than four months still net less.)
- The annual becomes a strong anchor: 67% less than paying monthly for a year. Most parents should pick it, which is the plan that survives the season-start churn.
- **Risk:** a higher monthly price may lower trial starts from parents who wanted to try one month cheaply. Unknown until there's data. Gate 1 sells only the $59.99 annual, so it doesn't test the monthly price; check monthly vs annual uptake after launch.

**What the lower price costs (be honest about this):**
- At the old draft price ($24.99/mo, $149.99/yr) the founder kept $21.24/mo or $127.49/yr.
- The new price **keeps 40% less per monthly payment and 60% less per annual payment**. That's fine with a free channel; with paid influencers it means every creator dollar has to bring in about 1.7–2.5× more paying parents.
- See "Influencer economics" below for the break-even math.

**One-time "Season Pass" test: dropped.**
- At $59.99/yr, the annual plan already costs about what a one-off 12-week block would.
- A third price point would split an already small test.
- Revisit only if pre-order buyers ask for a non-renewing option.

**Billing to a parent on iOS.**
- For teens in Apple Family Sharing, **Ask to Buy** routes the purchase to the parent's device.
- Also offer a "Send to parent" share link that opens the App Store or a web checkout. On the US storefront, Apple's Guideline 3.1.1(a) allows links to web checkout; keep in-app purchase too (3.1.3(b)). Details and the pending court case are in [09](09-founder-answers.md#5-ios-and-android-how-hard-is-it).

## Influencer economics (paid micro-creators)

_Founder decision, 2026-12-18: the channel is **paid micro-influencer marketing**. The founder no longer coaches at a school, so there is no team or parent-group channel._

**What creators charge.** These are published by influencer platforms and agencies. They are vendor data sets, not independent studies, but each one reports **measured payments** with a sample size, not just a rate card.

| Source (date) | What it measured | Median fee per post or campaign |
|---|---|---|
| [Kolect](https://www.kolect.ai/guides/influencer-rates) (deals Aug 2025–Oct 2026, 120K+ collaborations) | TikTok, **health & fitness** niche | **$250** |
| Kolect (same data) | Micro creators (10K–100K followers), all platforms | $400 (middle half $250–$650) |
| [Upfluence](https://www.upfluence.com/influencer-marketing/how-much-should-you-pay-influencers-6-factors-to-consider/) (Jan 2025–Nov 2026, 9,400 payments in this tier) | Creators with 10K–50K followers | **$214** (middle half $83–$475) |
| [Kiko](https://meetkiko.com/resources/creator-rates-consumer-apps/) (Nov 2025–Oct 2026, 11 deals) | TikTok, **health & fitness apps**, creators with 50K–250K median views | **$850** (p25–p75 $600–$1,200) |
| Kiko (same data) | TikTok, creators with under 50K median views (all app categories) | $300 |

- **No source breaks out HS-sports or speed-training creators.** Their rates are an **ASSUMPTION** inside the $150–$850 range above.
- Usage rights (running the creator's video as your own ad) cost extra: +20–50% for 3–12 months, per inBeat as quoted by Kiko. Leave them out of the first test.

**Break-even cost per paying parent.** The lifetime inputs are **ASSUMPTIONs**: no retention data exists yet.

| Input | Value | Basis |
|---|---|---|
| Net per monthly payer | $12.74 × **4 months** = **$50.96** | **ASSUMPTION:** one off-season. 06b expects churn at the season start |
| Net per annual payer, year 1 | **$50.99** | Renewal not counted (unknown) |
| Plan mix | **50% monthly, 50% annual** | **ASSUMPTION**; at $14.99 the mix barely matters, because both plans net about $51 |
| **Blended year-1 net per payer** | **≈ $51** | (50.96 + 50.99) ÷ 2 = $50.98 |

**What that means per post:**
- A **$250** post (Kolect's fitness TikTok median) has to produce **≥5 paying parents** to break even ($250 ÷ $50.98 = 4.9).
- An **$850** post (Kiko's fitness-app median) has to produce **about 17**.
- Published app benchmarks don't make this look easy. Paid-social iOS cost per install for health and fitness tracking apps is **$2–$6** ([IdeaEquity citing Admiral Media](https://ideaequity.ai/blog/cost-per-install-benchmarks-2026), 2026-08-27).
  - At $4 per install, break-even needs **≥7.8% of installs to become paying parents** ($4 ÷ $50.98).
  - That bar is high. **ASSUMPTION:** consumer apps often convert low single-digit percentages of installs to paid; verify with your own pilot data.
- **The founder's 175K-follower lead** is mid-tier, not micro: Kolect's median Instagram mid-tier post is $650, so it needs ≈13 paying parents to break even ($650 ÷ $50.98). Use it as one of the Gate 1 creators, ideally on a fee-plus-per-pre-order deal ([09](09-founder-answers.md#4-creators-the-175k-lead)).
- **Plainly:** even at $14.99/$59.99, paid acquisition only works if creators send *warm* traffic (athletes who ask a parent the same day) or if payers stay well past one off-season. Gate 1 below tests the first; the concierge pilot tests the second.

## Paywall: where and when

1. **Onboarding, free path:** role → **sport** → position (football maps it to Skill, Big Skill or Lineman) → **season start date** → days/week → equipment.
2. **The plan timeline preview appears.** The athlete sees the whole phased block counted back from the date, but only the Foundations workouts are unlocked.
3. **Parent clearance, then Day 1 free:** the athlete sends a link to a parent, who accepts the terms and answers the two clearance questions on the web (S1; about 30 seconds, **ASSUMPTION**). Then the athlete completes the first Foundations session (the aha moment: "this feels like a real coach").
   - **Trade-off, plainly:** this puts a parent step before the first workout, which will cost some teen sign-ups (**ASSUMPTION**: unmeasured). It also brings the buyer in on day 1, which the paywall needs anyway. Track the share of athletes whose parent completes clearance within 48 hours.
4. **After the first session, a soft paywall appears:** "Unlock your [Football / Lineman] plan for [Aug 4]: 63 days." Buttons: **Ask a parent** (Ask to Buy, or a share link to the web checkout, which works for Android parents too; US storefront only, per Apple Guideline 3.1.1(a), see [09](09-founder-answers.md#5-ios-and-android-how-hard-is-it)) or **Maybe later**.
5. **Parent landing:** the parent sees the plan preview, how it follows youth training guidelines, and the price, and starts the 7-day trial. (Terms and the clearance check were already done in step 3; no workout, free or paid, unlocks without them.)
6. **Ongoing, in context:**
   - tapping a locked sport-specific day shows the paywall;
   - the Sunday recap for free users shows the streak plus a locked "full report";
   - after Test Day, "see what your sport plan targets next" appears.
   - Never mid-workout.

## Key iOS screens

1. **Welcome / role:** "I'm the athlete" or "I'm the parent."
2. **Sport, position & season date:** sport first (all sports listed), then position (football: mapped to Skill, Big Skill or Lineman), then a date picker for the first practice.
3. **Setup:** days per week, equipment, training experience, age (13+ gate).
4. **Plan timeline:** phases as blocks on a horizontal timeline, with the countdown on top.
5. **Paywall / Ask a parent:** the plan preview, the parent value, prices, and the Ask to Buy button.
6. **Today:** the countdown, today's session card, the readiness check, the weekly streak dots.
7. **Workout player:** one exercise per screen; looping 3D animation, a founder-filmed "Coach drill" clip, or a cone diagram for field drills; cues, set logger, rest timer, swap.
8. **Session complete:** volume summary, PR badges, "x days to [season]."
9. **Test Day:** guided tests with how-to animation or diagram and entry fields.
10. **Progress:** test charts, session history, shareable progress card.
11. **Parent home (web):** this week's sessions, the latest test results, the current phase plus "how this follows youth guidelines," upcoming dates.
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
- **General wellness only.** No claims to prevent or treat injury, no "safe for growth plates" medical claims; the guideline notes describe *coaching practice* (technique first, gradual load), not medical outcomes.
- **Data:** no ad SDKs, no selling or sharing data; minimal profile (first name, age, sport). Teen data is visible only to the linked parent. **ASSUMPTION:** a legal review of state teen-privacy and health-data rules before launch.
- **Influencer posts are ads.** The FTC's Endorsement Guides require paid creators to disclose the connection "clearly and conspicuously" ([16 CFR 255.5](https://www.ecfr.gov/current/title-16/section-255.5), current as of 2026-10-01). The disclosure goes in the video itself, not just the caption ([FTC, Disclosures 101](https://www.govinfo.gov/content/pkg/GOVPUB-FT-PURL-gpo138649/pdf/GOVPUB-FT-PURL-gpo138649.pdf)). Put it in every creator contract.
- **Creators may not make claims the app can't:** no "injury-proof," no "safe for growth plates," no guaranteed results. Every creator brief carries the claims list; review each video before it posts.
- **Insurance isn't legally required, and the founder hasn't decided.** Recommended before the concierge pilot: trainer policies cost $159–$250/yr, but **no policy page we read says it covers a subscription app** (**ASSUMPTION**: may need a different policy). **If there's no insurance at Gate 1, the lead magnet carries no workouts:** a sample plan timeline or a parent checklist instead of the free 2-week plan. A privacy policy and pre-order refund terms are required either way ([09](09-founder-answers.md#2-liability-insurance-terms-and-a-safety-protocol)).
- **Safety protocol S1–S9** runs in the app: parent clearance (current sports physical, no doctor's restriction) before any session, stop signs, barbell lifts only with an adult present, an "I got hurt" button that pauses the plan. User-facing name: "training guardrails," never "safe" ([08](08-ai-build-plan.md#safety-protocol-s1s9-enforced-in-the-app)).
- **A parent's waiver may not bind the child.** Surveys disagree on the counts, but many states refuse or haven't settled whether a parent can sign away a minor's injury claim. Collect it anyway; rely on insurance and conservative programming ([09](09-founder-answers.md#parent-waiver-collect-it-but-dont-rely-on-it)).
- **The founder's bio states only what's true and checkable** (former D1 FBS coach at Temple: title, years). Never "certified" until he is; no Temple logos or anything implying endorsement (**ASSUMPTION**, legal).
- **Teen data from ads.** Many viewers will be 13–17. Ask for the *parent's* email on the landing page where possible. **ASSUMPTION:** collecting teen emails and running ads to teens may trigger state minor-privacy rules; include it in the legal review.

## Build notes for a solo builder (Claude Code)

The full plan, with a named check for every AI step, is in [08-ai-build-plan.md](08-ai-build-plan.md).

- **Stack:**
  - SwiftUI.
  - StoreKit 2 (auto-renewing monthly and annual subscriptions).
  - WidgetKit.
  - A simple backend plus a **web parent page** for the recap and the web checkout (Supabase or similar; CloudKit sharing would exclude Android parents).
  - Push notifications.
- **Plan engine:** signed JSON sessions per position group and phase, plus rules for progression, equipment swaps and the readiness swap. The engine assembles the 48 variants (3 football groups + 1 general track × 3 equipment levels × 4 day options).
  - AI drafts the sessions; the founder signs off each one, so he reviews dozens of sessions, not ~240 separate plans.
  - An automated validator enforces youth-training rules from the NSCA position statement.
  - **No LLM at runtime.**
- **Exercise demos: no studio filming, and no AI-generated exercise video.**
  - Prototype with the free CrossFitOS library (CC BY-SA 4.0, credit required).
  - Before launch, buy a one-time licensed pack: MoveKit Complete is $399 for 697 exercises, with no attribution.
  - The two libraries together cover **61 of 78** moves on a draft football list.
  - The 17 gaps are mostly speed and agility drills. They get coded cone-and-arrow diagrams, swaps, or short clips **the founder films himself** (adults only, reviewed by the certified reviewer). Details are in 08.
- **Realistic MVP:** 6–10 weeks for one sport (football) with 3 equipment levels. **ASSUMPTION:** a judgment, not an estimate from code. 08 explains the change from the earlier 10–14 weeks.

## Validation before building (from the 06b gates, made concrete)

| Step | What exactly | "Go" result |
|---|---|---|
| **1. Paid creator test + pre-sale** (weeks 1–3) | **Landing page:** the value prop, a sample football timeline, "Get the free 2-week Foundations plan" (parent email; **only if insured**, otherwise a sample plan timeline or parent checklist with no workouts), a "Send this to my parent" button for teens, and a **"Founding family" pre-order: $59.99 for the first year** (web checkout, fully refundable if the app doesn't ship).<br>**Traffic:** **$1,500** (**ASSUMPTION**: about six micro-creators at ~$250 a post, per the medians above) for one disclosed TikTok or Reel each, from HS football training or speed creators with mostly US audiences. Ask each for an audience-age screenshot before paying.<br>**Tracking:** each creator gets their own link or code, so cost per email and per pre-order are known **per creator** | **Go: ≥30 paid pre-orders (≤$50 each, about the $50.99 a year-1 annual payer nets) and ≥150 parent emails (≤$10 each).**<br>**Retest once (≤$1,000 more, new creators or hook):** 15–29 pre-orders.<br>**Stop B and review:** <15 pre-orders or <50 emails. What comes next is decide then (founder, 2026-12-18); runner-up A is the documented option.<br>Drop any single creator whose post costs >$20 per email |
| **2. Concierge** (weeks 4–12) | Run the pre-order families on Google Sheets or TrainHeroic plus a hand-written Sunday parent email; you review one form video per athlete per week. **Cap it at 15 athletes:** at 20 min each, 30 would take all ~10 h/week the founder has ([09](09-founder-answers.md#3-time-10-hours-a-week-sets-the-size-of-every-step)). Families past 15 get the written plan and Sunday email without video review, or a refund | ≥60% of sessions logged; ≥40% of parents "very disappointed" without it (Sean Ellis); ≥5 referrals; ≤20 min per athlete per week; **≥50% say they'd keep paying after the season starts** (**ASSUMPTION** threshold: tests the 4-month lifetime assumption above) |
| **3. Build the MVP** | Only after Gate 2 passes | After launch: trial → paid ≥15%; month-2 renewal ≥60%; ≥40% stay paid through the season start |
