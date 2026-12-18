# Phase 4 — Pain Scoring

*Scored 2026-12-18 from the 164 complaints in `03-pain-points.md`, the market data in `01-markets.md`, and the supply counts in `02-niches.md`.*

## Rubric (1–10 each)

| Criterion | Weight | What a 10 looks like | What a 1 looks like | Evidence used |
|---|---|---|---|---|
| **Frequency** | 20% | Most complaints in the sample *and* a very large affected population | Isolated mentions, tiny population | Theme count *n* in Phase 3 (17→10, 15→9, 11–12→8, 9–10→7, 8→6, 6–7→5, 5→4, 3–4→3, 2→1), **+1** if the population is very large (GLP-1 users: KFF 12% of US adults on a GLP-1 now, 18% ever; women in peri/menopause). Coaches get no bump because of seasonality. |
| **Intensity** | 20% | Distress language, quitting the drug or sport, crying, "hopeless" | Mild annoyance | Wording of the Phase 3 quotes and the consequences people report |
| **WTP** | 20% | Already paying for substitutes (trainers, coaching, courses) and asking for a cheaper or better paid option | Expects free; resents fees | "WTP sign" column in Phase 3 |
| **Competition gap** | 15% | Nobody serves the exact job; the closest apps are tiny or broken | Large incumbents already do it well | Phase 2 App Store counts and the competitors named by users |
| **Daily/weekly use** | 15% | Natural use every day | Seasonal or once in a while | How often the job naturally recurs |
| **Solo-build feasibility** | 10% | One person can ship an iOS MVP in 8–12 weeks: no hardware, no network effects, no regulated claims | Needs two-sided network, hardware, or medical functions | Build judgment (**ASSUMPTION**: based on standard SwiftUI + HealthKit + an LLM API; not a code estimate) |

⚑ marks themes that aren't a user job an app can own (a competitor's weakness, a cost or insurance problem, or a free workaround). They're scored for completeness but can't be picked as the #1 pain.

## Ranked table (with the math)
| Rank | ID | Pain theme | n | Freq ×.20 | Intensity ×.20 | WTP ×.20 | Gap ×.15 | Use ×.15 | Solo ×.10 | **Score** | Math |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | N3-B | Midlife: recovery/joint pain/fatigue — programs don't adapt | 11 | 8 | 8 | 7 | 7 | 9 | 7 | **7.70** | 1.60+1.60+1.40+1.05+1.35+0.70 |
| 2 | N2-A | Off-ramp: regain feared / happening despite effort | 12 | 9 | 9 | 5 | 7 | 8 | 6 | **7.45** | 1.80+1.80+1.00+1.05+1.20+0.60 |
| 3 | N1-A | GLP-1: no plan — 'tell me what to do today' | 11 | 8 | 7 | 5 | 8 | 9 | 8 | **7.35** | 1.60+1.40+1.00+1.20+1.35+0.80 |
| 4 | N2-D | Off-ramp: no roadmap (taper behaviour, maintenance kcal, 'normal' regain) | 11 | 8 | 8 | 6 | 8 | 7 | 7 | **7.35** | 1.60+1.60+1.20+1.20+1.05+0.70 |
| 5 | N3-A | Midlife: choice paralysis — plan made for my stage | 10 | 7 | 6 | 8 | 5 | 9 | 8 | **7.10** | 1.40+1.20+1.60+0.75+1.35+0.80 |
| 6 | N2-B | Off-ramp: food noise / appetite rebound | 9 | 7 | 9 | 4 | 5 | 9 | 5 | **6.60** | 1.40+1.80+0.80+0.75+1.35+0.50 |
| 7 | N1-D | GLP-1: visible strength/shape loss + measurement anxiety | 9 | 7 | 8 | 6 | 6 | 5 | 6 | **6.45** | 1.40+1.60+1.20+0.90+0.75+0.60 |
| 8 | N1-C | GLP-1: fatigue & shot-cycle energy dips | 7 | 5 | 7 | 3 | 9 | 8 | 8 | **6.35** | 1.00+1.40+0.60+1.35+1.20+0.80 |
| 9 | N3-D | Midlife: adherence + cost of accountability | 4 | 3 | 6 | 9 | 6 | 9 | 5 | **6.35** | 0.60+1.20+1.80+0.90+1.35+0.50 |
| 10 | N1-B | GLP-1: can't eat enough protein | 8 | 6 | 7 | 4 | 4 | 10 | 7 | **6.20** | 1.20+1.40+0.80+0.60+1.50+0.70 |
| 11 | N3-E | Midlife: women's apps buggy / billing traps (competitor weakness) ⚑ | 12 | 8 | 5 | 4 | 6 | 8 | 7 | **6.20** | 1.60+1.00+0.80+0.90+1.20+0.70 |
| 12 | N4-A | Coach: doesn't know what to teach; planning eats hours | 17 | 10 | 6 | 4 | 4 | 5 | 8 | **6.15** | 2.00+1.20+0.80+0.60+0.75+0.80 |
| 13 | N2-E | Off-ramp: muscle loss discovered at the off-ramp | 3 | 3 | 6 | 4 | 7 | 7 | 8 | **5.50** | 0.60+1.20+0.80+1.05+1.05+0.80 |
| 14 | N3-C | Midlife: effort without results | 5 | 4 | 7 | 5 | 4 | 6 | 5 | **5.20** | 0.80+1.40+1.00+0.60+0.90+0.50 |
| 15 | N4-C | Coach: existing apps bloated/ads/mandated (competitor weakness) ⚑ | 15 | 9 | 5 | 2 | 4 | 5 | 5 | **5.05** | 1.80+1.00+0.40+0.60+0.75+0.50 |
| 16 | N1-E | GLP-1: apps log but don't coach; price resistance ⚑ | 6 | 4 | 4 | 2 | 5 | 6 | 8 | **4.45** | 0.80+0.80+0.40+0.75+0.90+0.80 |
| 17 | N4-B | Coach: parents/attendance/admin burnout ⚑ | 6 | 4 | 8 | 2 | 2 | 5 | 4 | **4.25** | 0.80+1.60+0.40+0.30+0.75+0.40 |
| 18 | N2-C | Off-ramp: cost/insurance forces stop ⚑ | 6 | 5 | 8 | 2 | 3 | 2 | 2 | **3.95** | 1.00+1.60+0.40+0.45+0.30+0.20 |
| 19 | N4-D | Coach: free paper/notes workarounds ⚑ | 2 | 1 | 2 | 1 | 3 | 5 | 9 | **2.90** | 0.20+0.40+0.20+0.45+0.75+0.90 |

## Why each top-10 score (short justifications)

| ID | Freq | Intensity | WTP | Gap | Use | Solo |
|---|---|---|---|---|---|---|
| **N3-B** | n=11 (→7) +1 large pop. = 8 | Pain stops training, "spend the next 4-5 days dying", PTs "don't know what to suggest" → 8 | Pays for massage 2–4×/mo, chiro, trainers; peri users pay for LADDER → 7 | Fitbod/Caliber/MacroFactor adjust to *performance*, not to *joint pain, sleep or recovery*; Evlo (joint-friendly) is small (1,636 ratings); users build DIY Claude/ChatGPT coaches → 7 | 3–4 workouts/wk plus a daily check-in → 9 | Check-in → rules/LLM adjustment; must avoid treatment claims → 7 |
| **N2-A** | n=12 (→8) +1 = 9 | "hopeless", "HATE how I look", 45 lb regain → 9 | Spends heavily on drugs and restarts, but stopping is often *caused* by money → 5 | No dedicated off-ramp app found; generic trackers exist → 7 | Daily weigh-ins and meals → 8 | Needs nutrition + weight trend + training + behavior; physiology limits what an app can promise → 6 |
| **N1-A** | n=11 (→7) +1 = 8 | Fear of "wasting", quitting the drug over strength loss → 7 | Pays trainers, but "can't afford a PT… paying for injections out of pocket" and GLP app-fee anger → 5 | GLP-1 strength apps: Pep Strength 18 ratings, Strongly 4; generic apps ignore shot day and appetite → 8 | 3–4 workouts/wk → 9 | Plan generator + shot-day rules, no hardware → 8 |
| **N2-D** | n=11 (→7) +1 = 8 | "freak out", no clinician guidance → 8 | Calibrate coaching, endocrinologist, "protect my investment" → 6 | Users write the playbook themselves on Reddit; no product packages it → 8 | Daily weigh-in band + weekly check-in, but the program has an *end date* → 7 | Weight trend + adaptive TDEE (MacroFactor proves this works) + checklist → 7 |
| **N3-A** | n=10 (→7) = 7 | "voice in my head… what if I'm choosing the wrong exercises" — paralysis more than pain → 6 | Considers paid courses; "AI rather than a real trainer is just fine"; Apple Fitness+ $90/yr → 8 | LADDER, Caliber, Evlo, EvolveYou and Peloton already sell "a plan" → 5 | 9 | 8 |
| **N2-B** | n=9 (→7) = 7 | "absolutely exhausting", "constant" → 9 | Supplements only → 4 | Noom, Lose It and others own habit/behavior; food noise is partly physiological → 5 | 9 | Hard to make a behavior app work; close to medical → 5 |
| **N1-D** | n=9 (→7) = 7 | "melted ice cream cone", strength halved → 8 | Pays for DEXA scans → 6 | Smart scales and DEXA exist; nobody interprets → 6 | Weekly/monthly → 5 | No body-comp measurement without hardware → 6 |
| **N1-C** | n=7 (→5) = 5 | Lifts ruined, rest days forced → 7 | None seen → 3 | **Nobody** schedules training around the injection cycle → 9 | Weekly rhythm → 8 | Simple rules → 8 |
| **N3-D** | n=4 (→3) = 3 | 6 | **Strongest WTP in dataset:** semi-private trainer for 1.5 yrs, Zoom trainer, "I pay so much that I have to show up" → 9 | Human-coach apps exist (prices checked in Phase 5) → 6 | 9 | Real accountability needs humans or very good AI → 5 |
| **N1-B** | n=8 (→6) = 6 | 7 | Buys shakes/bars → 4 | MyFitnessPal, Cal AI, MacroFactor and every GLP tracker log protein → 4 | Daily → 10 | 7 |
| **N4-A** | n=17 (→10) = 10 | Dread, "feel like a fraud", burnout → 6 | One coach asks for a paid program, but $13/mo is resisted and free tools are expected → 4 | MOJO drill library, Coach D, XOGridmaker (free), goalit.io, saideline, Playmaker X, flagfootballcoach.ca → 4 | In season only (~3–4 months/yr) → 5 | 8 |

## Sensitivity check: is the ranking robust?

Every criterion score was randomly moved by −1, 0 or +1 (10,000 runs). These are the shares of runs where each theme came out #1 or in the top 3:

| ID | % runs ranked #1 | % runs in top 3 |
|---|---|---|
| N3-B | 52% | 90% |
| N2-A | 20% | 69% |
| N1-A | 12% | 56% |
| N2-D | 12% | 56% |
| N3-A | 3% | 26% |
| N2-B | 0% | 2% |
| N1-D | 0% | 1% |
| N1-C | 0% | 0% |


**Read:** N3-B wins about half the runs and makes the top 3 in 90% of them. Positions #2–#4 (N2-A, N1-A, N2-D) are close to a coin flip. My scoring can't separate them, so the competitor analysis in Phase 5 should decide.

## Grouping pains into products

Several top pains are really the same product:

| Product opportunity | Pains it covers (score) | Mean score |
|---|---|---|
| **α — Adaptive strength for women 40+ (peri/menopause)** | N3-B 7.70 · N3-A 7.10 · N3-D 6.35 | **7.05** |
| **β — GLP-1 off-ramp maintenance coach** | N2-A 7.45 · N2-D 7.35 · N2-B 6.60 | **7.13** |
| **γ — GLP-1 on-drug strength plan** | N1-A 7.35 · N1-D 6.45 · N1-C 6.35 | **6.72** |
| β+γ combined — "GLP-1 strength, on and off the drug" | the six above | 6.93 |
| δ — Volunteer youth coach practice planner | N4-A 6.15 | 6.15 |

**Brutal-honesty cuts at this stage**
- **δ (youth coach) is out.** It has the most complaints (n=17), but WTP is low, it's seasonal, the space is crowded with free tools, and the user churns when their kid ages out. It scores last of the four products. Your coaching background is a tiebreaker only, and it can't save a 6.15.
- **β's top pain is partly unfixable by an app.** Regain after stopping a GLP-1 is largely physiological. An app can support behavior, but it can't promise outcomes. That honesty limit drags its WTP and solo-feasibility scores down.
- **α and β/γ are effectively tied on score.** The split comes from *risk*: α has stronger WTP but bigger competitors (LADDER is #1 grossing in H&F), while β/γ face less competition but weaker WTP and medical-adjacent claims.

## Top 3 pains → Phase 5 competitor analysis

1. **N3-B** — Midlife women: training that adapts to recovery, joint pain and fatigue (product α)
2. **N2-A (+N2-D)** — GLP-1 off-ramp: keeping weight off with a roadmap after stopping (product β)
3. **N1-A** — GLP-1 users: a "tell me what to do today" strength plan to protect muscle (product γ)
