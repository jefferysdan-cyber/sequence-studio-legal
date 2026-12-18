# Phase 5 — Competitor Analysis (Top 3 Pains)

*Compiled 2026-12-18. This covers the top 3 pains from Phase 4 (`04-scoring.md`), with the top 5 competitors for each pain, plus the 2026 wave of new entrants that Phase 4 did not account for.*

## TL;DR

1. **All three gaps are closing fast. Phase 4 overstated "Competition gap."** Between Jan and Dec 2026, at least **21 new apps or programs** launched with the exact mechanics these pains call for. I listed 9 for midlife adaptive strength, 9 for the GLP-1 off-ramp and 3 for GLP-1 on-drug strength. Examples: a morning check-in that adjusts today's workout, a "keep it off after GLP-1" maintenance plan, and strength sessions timed to the shot day. Almost none of them has traction: most have **0–30 App Store ratings**.
2. **What wins is distribution, not features.** The midlife-women apps that do have traction are creator-led: Menovation (258 ratings in 15 months, launched to an existing workout community), Evlo, Strength by Mari, and LADDER's coach teams. Feature-led indie entrants are stuck near zero.
3. **The WTP gap between niches is large and visible in prices.**
   - Midlife strength apps sell at **$28.99–$55.99/mo**: Evlo $55.99, LADDER PRO $29.99, Menovation $28.99.
   - GLP-1 apps cluster at **$6.99–$14.99/mo or $39.99–$59.99/yr**. This matches the Phase 3 complaint "I pay enough for my meds."
4. **Re-scored with the corrected gap, α (midlife adaptive strength) stays #1, and the lead widens** (see the table at the end). Phase 6 has to deal with the crowding head-on.

## Method and source status

| Source | Status | Used for |
|---|---|---|
| iTunes Search/Lookup API (through Apify web-fetch) | ✅ 2026-12-18 | Rating counts, release dates, listing text, prices in descriptions |
| App Store product pages (through Parallel web_fetch) | ✅ cached 2026-12-05 to 2026-12-18 | **In-App Purchase price lists** |
| App Store review RSS, most recent (through Apify) | ✅ 2026-12-18 | 1–3★ complaints: Fitbod, Caliber, LADDER, MacroFactor, MacroFactor Workouts, Noom, MeAgain (new); EvolveYou, Mari, Shotsy, Pep (Phase 3) |
| Company pricing pages (Calibrate, WW, Found, Ro, Noom blog) | ✅ through Parallel search | Program prices |
| New-entrant sites (Maren, Polaris, Attune, Second Spring, Phaes, Atunelle, Reign, GLP-Done, Kept, Holdfast, Ellie, Steadie, OffRamp, No Regain, Toward, Heald) | ✅ through Parallel search excerpts | Features, prices |
| Firecrawl | ❌ out of credits (402) | — |
| TikTok, Instagram and YouTube comments on competitor content | ⚠️ not collected (vidIQ charges credits; awaiting approval) | — |
| App reviews for WW, Calibrate, Found, Wild.AI, Maren, Polaris | ⚠️ not collected | Complaints there are marked "not collected" |

**How to read App Store prices.** A listing shows every price point the developer has set up: legacy prices, intro offers, A/B-test prices and tiers. Apple does not label the billing period. The "standard" price I name is **my inference** (the most frequent or most plausible price point) and is marked *(inferred)*. Prices quoted inside the developer's own description are marked *(listing text)*.

---

## Pain #1 — N3-B: Midlife women need training that adapts to recovery, joint pain and fatigue (product α)

### Top 5 competitors

| | **LADDER** | **Evlo Fitness** | **Fitbod** | **EvolveYou** | **Menovation** |
|---|---|---|---|---|---|
| Traction | 236K ratings, 5.0; **#6 Health & Fitness** chart; Editors' Choice | 1.6K ratings, 4.9 | 293K ratings, 4.8; #29 H&F free | 20K ratings, 4.8 | 258 ratings, 4.9 (launched 2025-09-07) |
| Monthly | PRO **$29.99** *(inferred)*; PRO+ $34.99, ELITE $44.99, ELITE+ $49.99 | **$55.99** (only price listed) | **$12.99** or $15.99 | $17.49–$24.99 | **$28.99** |
| Annual | PRO **$179.99**; PRO+ $329.99; ELITE $449.99; ELITE+ $479.99 | not listed | **$79.99** or $95.99 | $70.00–$139.99 (quarterly $49.99–$54.99) | **$199.99** (quarterly $69.99) |
| Trial | 7 days free, "NO PAYMENT collected during trial" *(listing text)* | Listing says both "14-day" and "7-day" free trial | Free trial; a Dec 2026 reviewer says a card is required up front | 7 days *(listing)*; a 2026-05 reviewer says "only 3 days" | Not stated |
| Free vs paid | No free tier | No free tier | No free tier (reviewers: "No free version") | No free tier | "Required subscription" |
| Best features | Coach-led teams with chat; a new weekly plan every week; edit-workout and swaps; plateau alerts; nutrition logging | Classes led by Doctors of Physical Therapy; "build muscle without burnout"; joint-friendly alternatives; manages fatigue | AI workout generator; **muscle-recovery model** from logged volume; non-linear periodization; Apple Watch | Structured programs; weekly planner; nutrition | 200+ classes (strength, Pilates, barre, yoga); symptom and cycle tracking; menopause education; recipes |
| Common complaints | Free YouTube is a substitute; AI nutrition doesn't work; peri users say there are "too many options" and they are "not seeing results anymore" (Reddit, Phase 3) | Price is the only complaint seen; the RSS feed has **no 1–3★ reviews** | **Charged after cancelling** (3 reviews, Dec 10–16); no free version; card required; bugs; "too much variety" | **Billing traps**; short trial; logging bugs; no Watch app | Video mods not shown; little pelvic-floor focus (minor) |
| Adapts to how she feels *today*? | Partly: the weekly plan lets you move days and edit sessions. No symptom input *(based on listing)* | Fixed classes with alternatives the user picks herself | Recovery estimated from logged volume. **No** sleep, joint or symptom input | No | Symptom tracking exists but **does not drive the workout** *(based on listing)* |

**Complaint evidence (quotes):**
- LADDER, 3★, 2026-12-15: *"There are too many apps and videos online you can find for free to justify paying for this membership."* [link](https://apps.apple.com/us/app/id1502936453?see-all=reviews)
- LADDER user, r/ladderapp, ≈2026-08: *"I'm also post-menopausal... they don't seem to be moving the needle as much as they did pre-menopause... I'm finding it hard to find other menopausers on here"* [link](https://reddit.com/r/ladderapp/comments/1vsl728/comment/p4m6i53/)
- LADDER user (late 40s), r/ladderapp, ≈2026-08: *"it feels like there's too many options... I need a starting point as a late-40s perimenopausal woman"* [link](https://www.reddit.com/r/ladderapp/comments/1w0wms5/flourish_for_the_out_of_shape_perimenopausal_woman/)
- Evlo, App Store page review: *"I wish the monthly subscription was more affordable"*. Another: *"it is more costly than other apps but I understand the value add of having only Dr's teach the classes... I have joint pains from an autoimmune issue"* [link](https://apps.apple.com/us/app/evlo-fitness/id1557238647)
- Fitbod, 1★, 2026-12-15: *"I canceled my subscription through Apple subscription way before the due date and they still charged me for the next one."* [link](https://apps.apple.com/us/app/id1041517543?see-all=reviews)
- Fitbod, 2★, 2026-12-10: *"the app keeps mixing in resistance bands and stretches... I wish there were better options to customize workouts"* [same link]
- EvolveYou, 1★, 2026-04-14: *"Beware, they'll keep charging you even though it looks like you cancelled the subscription."* [link](https://apps.apple.com/us/app/id1446735127?see-all=reviews)

### Also in the market (incumbents)

| App | Ratings | Price | Note |
|---|---|---|---|
| Caliber | 7.7K, 4.8 | **Free tier**; Plus $12/mo or $72/yr (also $9, $36, $54 variants); 1:1 coaching (price not on App Store) | A menopause Redditor uses the free tier as her workaround (Phase 3). Complaints: "extremely limited exercises" (2026-10-16), "not free like they said in the ad" (2026-07-17) |
| MacroFactor Workouts | 5.3K, 4.8 (launched 2026-01-12) | $11.99/mo, $47.99/6 mo, $71.99/yr; 7-day trial; no free tier *(listing text)* | Adaptive progression. Complaints: "Overcomplicated and not Beginner friendly" (2026-10-23), "generated for a general population" (2026-08-24) [link](https://apps.apple.com/us/app/id6737156524?see-all=reviews) |
| Strength by Mari | 6.3K, 4.5 | $11.99/mo, $59.99/6 mo, $99.99/yr | "No update in 2 years" (Phase 3): a neglected creator app |
| StrongEra (formerly Fortify Strength 40+) | 163, 4.7 | $9.99–$14.99/mo, $49.99–$79.99/yr, lifetime $199.99; 7-day trial | The only incumbent explicitly for women 40+; small |

### ⚠️ 2026 wave: apps with a "morning check-in adjusts today's strength session for perimenopause" mechanic

| Entrant | What adapts | Price | Traction |
|---|---|---|---|
| **Maren** (maren.health) | 60-sec check-in (sleep, soreness, yesterday's load) gives a hard/light/rest call and **adjusts volume by %**; "joint mileage is respected" | **Free** daily call; Premium **£17.99/mo** or £139.99/yr; 14-day trial | Launch phase (no US App Store data retrieved) |
| **Polaris Health** | Coach chat check-in; a rough night shortens the lift but "the session stays in"; works around injuries | **$19.99/mo or $149.99/yr** (founding price); 21 days free, no card | Not retrieved |
| **Attune** | 30-sec check-in plus Oura/WHOOP data sets readiness; **perimenopause AND GLP-1 modes** | **From $24.99/mo** | **0 US ratings** (released 2026-04-11) |
| **Second Spring** | Check-in (sleep, joints, hot flashes) gives deloads and **joint-friendly swaps** | $19/mo early-bird | **Pre-launch** (waitlist) |
| **Phaes** | Check-in plus cycle plus MHT logging drive a weekly adaptive plan | Coach tier $9.99/mo or $69.99/yr | Not retrieved |
| **Atunelle** | Check-in (energy, pain, time, hot flashes) sets today's intensity and duration | $12.99/mo or $89.99/yr | Not retrieved |
| **Wild.AI** | Training load adapted to cycle phase, peri and post-menopause, plus wearables | Free tier; $79.99/yr | Not retrieved |
| **Reign Strength** | Weekly check-in rewrites next week's plan (human coach brand) | **$99/mo** | Not retrieved |
| Lila (nutrition, not strength) | AI peri weight-loss coach | $5.99–$69.99 price points; yearly $39.99–$79.99 | 1.7K ratings; bug complaints |

Sources: [maren.health](https://maren.health/), [polarishealth.ai](https://polarishealth.ai/for/perimenopause-strength), [attuneapp.io](https://attuneapp.io/), [secondspring](https://secondspring.merrowby.com/), [tryphaes.com](https://tryphaes.com/), [atunelle.com](https://atunelle.com/features), [nooktool list (Wild.AI)](https://nooktool.com/lists/best-perimenopause-apps/), [reign.care](https://reign.care/strength), [Lila App Store](https://apps.apple.com/us/app/id6667108028)

### The gap for N3-B (revised)

- **Phase 4 assumed:** nobody adapts the session to her symptoms. **Now false.** At least 8 apps ship that exact mechanic.
- **Still open:**
  1. **Nobody with scale does it.** LADDER, Fitbod and EvolveYou don't take symptom input. Evlo is joint-friendly but fixed-class and costs $55.99/mo.
  2. **The adaptive entrants are mostly unproven**: 0 ratings, pre-launch, or UK-first.
  3. **Progress proof is weak everywhere.** Phase 3 recorded "you can't really see a graph of improvement" (Mari) and LADDER peri users "not seeing results."
  4. **Billing trust is a live weakness at incumbents** (Fitbod, EvolveYou, Noom, MeAgain). Honest billing is a cheap differentiator.
- **Revised Competition-gap score: 7 → 4.**

---

## Pain #2 — N2-A / N2-D: GLP-1 off-ramp, keeping weight off with a roadmap after stopping (product β)

### Top 5 competitors

| | **Noom** (Weight + GLP-1 Companion) | **WeightWatchers** | **MacroFactor** | **Calibrate** | **Found** |
|---|---|---|---|---|---|
| Traction | 875K ratings, 4.7 | 2.37M ratings, 4.84 | 25.5K ratings, 4.84 | 5.5K ratings, 4.78 (members-only app) | Not retrieved |
| Monthly | GLP-1 program **$29 first month, then $39/mo with a 12-month commitment**; meds extra *(listing text)* | Core **$12/mo**; Core+ **$22/mo** (includes the "GLP-1 Success Program"); Med+ $74/mo (12-month plans) | **$11.99** | **$199/mo, 3-month commitment** ($597) | Branded-med plan **$49–$149/mo** (insurance/cash, by term); meds extra |
| Annual | Noom Weight **$209/yr** *(listing text)*; a reviewer says "$160 every three months" | 12-month plans as above | **$71.99** ($47.99 per 6 mo) | n/a | 12-month term from $49/mo (insured) or $99/mo (cash) |
| Trial | Varies; a reviewer reports a 30-day period and a partial refund | 14 days free on Core offer to 2026-12-31 (third-party) | Free trial; no free tier | None | None |
| Free vs paid | Limited free; paywall complaints | No free plan | No free tier | Paid program only | Paid program only |
| Best features | **"Support for tapering off medication safely"**; Muscle Defense™ workouts; lessons; coaching | Points system; workshops; GLP-1 tools; dietitians (Core+) | **Adaptive TDEE**: recalculates the calorie target weekly from weight trend and intake. The best existing maintenance engine | Clinician plus 1:1 video coaching plus curriculum; "18% average weight loss, sustained for two years" *(their claim)* | Dedicated **"Maintenance" track**; dietitian support |
| Common complaints | Rewards "bait and switch"; price ("Noom got expensive!"); bugs and sync; hard to cancel. Regain story: *"I didn't continue subscribing because I thought maintenance would be simple... I gained everything back and then some"* (1★, 2026-11-15) | Not collected | Hard to use ("not intuitive at all", 2026-11-09); food database accuracy; AI coach keeps cutting calories below goal (2026-12-06) | Not collected | Not collected |

Sources: [Noom App Store](https://apps.apple.com/us/app/noom-weight-loss-food-tracker/id634598719), [Noom vs Ro blog, 2026-02-06](https://www.noom.com/blog/weight-management/noom-vs-ro-for-weight-loss/), [WW plans](https://www.weightwatchers.com/us/plans), [MacroFactor App Store](https://apps.apple.com/us/app/macrofactor-macro-tracker/id1553503471), [Calibrate pricing](https://www.joincalibrate.com/pricing), [Found pricing](https://www.joinfound.com/pricing). Noom reviews: [link](https://apps.apple.com/us/app/id634598719?see-all=reviews). MacroFactor reviews: [link](https://apps.apple.com/us/app/id1553503471?see-all=reviews).

Also relevant: **MyFitnessPal** (2.4M ratings): Premium $19.99/mo or $79.99/yr (also $9.99 and $49.99 price points); added GLP-1 dose logging. **Ro Body**: $39 first month, then $74–$149/mo plus meds ([ro.co](http://ro.co/weight-loss/pricing)).

### ⚠️ 2026 wave: "keep it off after GLP-1" apps and programs

| Entrant | Core mechanic | Price | Traction |
|---|---|---|---|
| **GLP-Done** | Daily check-in (protein, strength, habits, sleep); "Hold the Line" weight band; taper log (never suggests a dose); 12 lessons | Free; Pro **$39.99/yr** or $6.99/mo | **0 ratings** (released 2026-07-03) |
| **Ellie** | Week-by-week "After Plan" from the last dose; Food Noise SOS; protein and strength floor | Free download | **1 rating** (released 2026-08-19) |
| **Kept** | 20-sec weigh-in, 7-day average band, a plan for food-noise moments | **$59.99/yr** or $14.99/mo | Not retrieved |
| **Holdfast** | Safe weight range, drift detector, **12-week transition program** | Free tier; Plus **$49.99/yr**; $3.99 Restart Kit | Not retrieved |
| **Steadie** (UK) | 12-month plan after the jab; short strength sessions; steady score | **£1.99/mo** launch price | Not retrieved |
| **OffRamp** | On-drug and off-ramp modes; regain-risk score; lifting plan; taper discussion plan (doses left blank) | $59.99/yr or $12.99/mo | **Waitlist** |
| **No Regain** | 60-sec daily check-in; consent-based report to the doctor; food-noise tool | **$39/mo** | Not retrieved |
| Toward Health (clinical) | Physician-led off-ramp, 15 visits | **$500 fee plus $500/mo × 6** | n/a |
| Heald (clinical) | Doctor-led dose step-down plus a strength plan | Not retrieved | n/a |

Sources: [glp-done.app](https://glp-done.app/), [getellie.app](https://getellie.app/), [keptoff.com](https://keptoff.com/), [holdfastapp.xyz](https://holdfastapp.xyz/), [getsteadieapp.com](https://www.getsteadieapp.com/), [offramp.coach](https://www.offramp.coach/), [noregainapp.com](https://noregainapp.com/), [toward.health](https://toward.health/glp-1-off-ramp), [iheald.com](https://iheald.com/glp-1-taper)

**A signal worth taking seriously:** an App Store search for "after glp-1 keep weight off" (2026-12-18) returns **GLP-1 dose trackers**, not off-ramp apps, and the trackers have big numbers: MeAgain 43K ratings, Olive 40K, Glowise 6.7K, Pep AI 4.1K, DreamMe 3.8K. Every dedicated off-ramp app sits at 0–1 ratings. Two readings fit this:
- (a) The off-ramp apps are 2–5 months old.
- (b) People leaving the drug **don't go looking for an app**, or they stay in their tracker or telehealth program.

The data can't separate the two yet. Reading (b) would be fatal for a standalone off-ramp app.

### The gap for N2-A / N2-D (revised)

- **Phase 4 assumed** "no roadmap product exists." **Now false.** At least 7 indie apps plus Noom's taper support, WW's GLP-1 program and clinical programs cover it.
- **Still open:** no off-ramp app has demonstrated pull. The incumbents that hold this user (Noom, WW, telehealth) bundle maintenance into $39–$199/mo programs the user is already leaving.
- **Revised Competition gap: N2-A 7 → 3; N2-D 8 → 3.**

---

## Pain #3 — N1-A: GLP-1 users need a "tell me what to do today" strength plan to protect muscle (product γ)

### Top 5 competitors

| | **MeAgain** | **Shotsy** | **Pep + Pep Strength** (Shred Apps) | **Noom GLP-1 Companion** | **Strongly** |
|---|---|---|---|---|---|
| Traction | 43K ratings, 4.8; #92 H&F free | 36K ratings, 4.8 | Pep 1K ratings, 4.7; **Pep Strength 18 ratings** (released 2026-09-05) | (inside Noom, 875K) | **4 ratings** (released 2026-06-12) |
| Monthly | Premium price points $14.99–$34.99 *(standard unclear)* | **$9.99** *(inferred)*; also $14.99 and $19.99 | **$9.99** | $29 first month, then $39/mo (12-month commitment) | **$8.99** |
| Annual | Price points $39.99–$119.99; a reviewer reports a "$100" renewal charge | **$39.99** *(inferred)*; also $59.99 | $29.99–$59.99; reviewer: "10 a month, or 40 a year" | — | **$59.99** |
| Trial | Not stated | 7 days (user review) | Advertised 7-day; one reviewer was charged $40 immediately | — | Not stated |
| Free vs paid | Free tracker; "some features require a subscription" | Basic free | Pep Pro paid; **Pep Strength is FREE** | Paid | Free download plus Pro |
| Best features | Dose log, estimated med level, food/protein, AI companion "Capy", community, PDF report for the doctor | Dose and med-level tracking, Health sync, Family Sharing | **"Short strength sessions planned around your shot day"**; shot day syncs from Pep; adjusts difficulty; "recovery days are scheduled" | **Muscle Defense™ workouts**; protein guidance; taper support | Progressive strength plus cardio; protein, water, fiber; **schedule workouts around injection fatigue** |
| Common complaints | "I cancelled this app months ago and they are still trying to charge me another $100.00" (1★, 2026-12-12); "Mostly very useful, AI is not helpful" | "$40 for health app access... I pay enough for my meds" (Phase 3) | Food scanner and logging accuracy; trial bait-and-switch; "Keeps track of injections, but that's about it" (Phase 3) | Noom-wide: price, rewards, bugs | Too few reviews to judge |

Sources: [MeAgain](https://apps.apple.com/us/app/meagain-glp-1-tracker-app/id6744178534) ([reviews](https://apps.apple.com/us/app/id6744178534?see-all=reviews)), [Shotsy](https://apps.apple.com/us/app/shotsy-glp-1-tracker/id6499510249), [Pep](https://apps.apple.com/us/app/pep/id6504788281), [Pep Strength](https://apps.apple.com/us/app/pep-strength/id6801743338), [Strongly](https://apps.apple.com/us/app/strongly-glp-1-fitness/id6777299441), [Noom](https://www.noom.com/blog/weight-management/noom-vs-ro-for-weight-loss/)

Also: Attune (GLP-1 mode, $24.99/mo, 0 ratings); OffRamp (on-drug lifting plan, waitlist); Pep AI by Zode (different developer, 4.1K ratings, $9.99/mo or $29.99–$49.99/yr, 3-day trial per a review).

### The gap for N1-A (revised)

- **Phase 4 gave this a Competition gap of 8**, "trackers log, nobody coaches." **Now false.**
  - Pep shipped a **free** shot-cycle strength companion in Sept 2026. That was the core of product γ, and Phase 3's JulieJT "easy day after the shot" idea is now a free feature.
  - Strongly, Noom Muscle Defense™ and Attune also cover it.
- **What remains:** better programming quality and progress proof (DEXA and strength tests). That is real but narrow, and it's hard to charge for when the market leaders give strength away free and users resist paying more than $40/yr.
- **Revised Competition gap: 8 → 3.**

---

## Re-scoring the top 5 with the corrected Competition gap

Only the gap input changed. Other inputs are unchanged from Phase 4. Gap weight = 15%, so the score moves by 0.15 × Δgap.

| Pain | Phase 4 score | Gap (old → new) | Δ | **Revised score** | New rank |
|---|---|---|---|---|---|
| N3-B Midlife: adapt to recovery and joints (α) | 7.70 | 7 → 4 | −0.45 | **7.25** | 1 |
| N3-A Midlife: choice paralysis (α) | 7.10 | 5 → 5 (already priced in) | 0 | **7.10** | 2 |
| N2-A Off-ramp: regain (β) | 7.45 | 7 → 3 | −0.60 | **6.85** | 3 |
| N2-D Off-ramp: no roadmap (β) | 7.35 | 8 → 3 | −0.75 | **6.60** | 4= |
| N1-A GLP-1: what to do today (γ) | 7.35 | 8 → 3 | −0.75 | **6.60** | 4= |

**Result:** cluster α now holds #1 and #2. Its lead over β grows from 0.25 to 0.40 points.

The **price evidence above backs the Phase 4 WTP inputs:**
- α competitors earn **$180–$672/yr per subscriber** at list price (LADDER PRO $179.99/yr; Evlo $55.99 × 12).
- β and γ apps earn **$40–$60/yr**.

## Cross-cutting takeaways for Phase 6

1. **Features are copyable in weeks.** The 2026 wave proves a solo builder can ship this. It also proves the next solo builder can.
2. **Creator distribution beats product.** Menovation (creator-led) got 258 ratings, against 0–30 for most feature-led entrants. The founder's go-to-market has to be explicit.
3. **Billing trust is an underpriced wedge.** Fitbod, EvolveYou, Noom, MeAgain and Pep all have recent complaints about being "charged after cancelling" or a trial that wasn't one.
4. **Regulatory pattern among new entrants:** each one states "never suggests a dose / not medical advice." Product γ and product β must do the same. α carries less risk but must not interpret symptoms (see the Phase 3 flags).
