# Phase 4b — Re-scoring with Founder fit at 25%

_Scored 2026-12-18 from [03b-pain-points-background.md](03b-pain-points-background.md) and [02b-niches-background.md](02b-niches-background.md), alongside the Round 1 leaders in [04-scoring.md](04-scoring.md) and [05-competitors.md](05-competitors.md)._

## Rubric changes vs Round 1

| Criterion | R1 weight | **R2 weight** | Scale |
|---|---|---|---|
| Frequency | 20% | **15%** | Same as R1. Theme count maps to a score (R1 table: 11–12→8, 9–10→7, 6–7→5…), and ⚑ competitor-weakness themes are excluded from the count. |
| Intensity | 20% | **15%** | Same as R1 |
| WTP | 20% | **15%** | Same as R1, and scored **for the buyer an iOS subscription would actually bill** |
| Competition gap | 15% | **12%** | Same as R1, using App Store counts and the 2026 entrants |
| Daily/weekly use | 15% | **11%** | Same as R1. Seasonal use and a hard end date are penalized |
| Solo-build | 10% | **7%** | Same as R1 (**ASSUMPTION**: SwiftUI + HealthKit + an LLM API; a judgment, not a code estimate) |
| **Founder fit** | — | **25%** | New. The mean of the three sub-scores below |

**Founder-fit scale.** Each sub-score runs 1–10.

| Sub-score | 10 looks like | 1 looks like |
|---|---|---|
| **Knows the buyer** | Has *been* this buyer or worked with them for years; can predict their objections | Never met one |
| **Can reach them** | Direct, free channels: their own team, staff room, gym floor, league, coaching clinics | Would need paid ads to a cold audience |
| **Real credibility** | The buyer would take training advice from them on title alone (coach, trainer) | The buyer would question why this person is building it |

**What I know about the founder:** sports management grad student, football coach, PT-gym intern, former fitness coach.

**ASSUMPTION:** that they coach at HS level and played the sport competitively themselves. Neither is stated. If either is false, Founder fit for B and A drops by about 1, which doesn't change the order: see the weight test below.

**Caveat on Frequency.** The Round 2 searches were narrower than Round 1's 164-complaint sample. Counts are comparable only roughly, so Frequency is the least reliable column in this table.

## Founder fit, by candidate

| ID | Knows the buyer | Can reach them | Credibility | **Fit** |
|---|---|---|---|---|
| **A** Ex-athlete comeback | 8: trained adult clients as a fitness coach and PT intern | 7: gym floor, rec leagues, grad-school sports network; still cold beyond that | 8: coach and trainer title | **8** |
| **B** HS off-season | 9: coaches HS-age athletes and talks to their parents | 8 at the time: team, parents' groups, other coaches. *(2026-12-18: the founder no longer coaches at a school, so reach is now paid; rescored to 4–5 in the addendum below)* | 9: "a football coach built it" | **9** (8.7) |
| **C** Self-scout | 10: is the user; already has tendency-report skills installed | 8: staff rooms, clinics | 9 | **9** |
| **D** Test prep | 5: generic fitness knowledge, not fire, police or military | 4: no community access | 6: trainer, but not a firefighter | **5** |
| **α** Midlife women | 2 | 3 | 4 | **3** |
| **β** GLP-1 off-ramp | 2 | 2 | 3 | **2** |
| **δ** Volunteer youth coach | 9 | 8 | 9 | **9** |

## Criterion scores and evidence

| ID | Freq | Intensity | WTP | Gap | Use | Solo |
|---|---|---|---|---|---|---|
| **A** | A1+A3 n=11 → **8**. A2 (injury, n=5) is folded in as a feature, not double-counted | Lost confidence and enjoyment, hamstring and Achilles injuries, "SO HARD" → **6**. Real, but not "hopeless" | Users already pay for adjacent things: Peak $39.99/mo, Volt $129.99/yr, Hyrox amateurs $150/yr–$115/mo. No direct league-player WTP quote → **6** | Volt, Peak, HYBRD and Nonstop exist. None is built for the "awkward middle ground" or a league start date; HYBRD reviewers can't even set a comp date. Hybrid apps are a 2026 entrant wave → **6** | 3–4 sessions/week around league seasons → **8** | Plan engine + calendar + check-ins. Content is the founder's own S&C knowledge → **8** |
| **B** | n=10 → **7** | Worried parent, "thrown money… everywhere" → **7** | Strongest: $2,400/yr trainers, $1,016/sport programs, Volt $129.99/yr, Tread remote programming → **8** | Volt (16,955 ratings) already sells sport-specific consumer plans at $129.99/yr; Tread and 180 sell on the web → **4** | 3–4×/week in the off-season; drops in-season (team lifts) → **7** | As A, plus a parent account, 13+ gating and exercise-video content → **7** |
| **C** | Ownable job C2+C3 n=6 → **5**, +1 because in-season it recurs weekly for every staff → **6**. C1 (Hudl cost) is ⚑ and excluded | High in season: "50 times" per play, late-night work → **7** | The program pays $1K–$12K, but that is B2B. The individual coach pays about $7/mo (PlayIQ) → **5** | Hudl is shipping AI self-scout reports (2026-10-27), and 5+ AI entrants arrived in 2026 (GridironHQ, SpiralXO, NXT1, iQSports, PlayIQ) plus QwikCut and GameStrat → **3** | Weekly for ~4 months, then near zero → **4** | Video ingestion and tagging, desktop-first, Hudl import → **4** |
| **D** | D1+D2 n=9 → **7**. D3 (ArmyFit bugs) is ⚑ | Career on the line, repeated fails → **9** | One-time $39–$139 dominates; subscriptions resented ("If [it] was a one time fee…") → **5** | Fire and police iOS supply is near empty (0–11 ratings); ArmyFit is buggy → **8** | Daily for 2–6 months, then gone → **6** | Test-specific plans; each agency's standard differs → **7** |
| **α** | R1 → 8 | 8 | 7 | Revised in Phase 5 → 4 | 9 | 7 |
| **β** | R1 → 9 | 9 | 5 | Revised in Phase 5 → 3 | 8 | 6 |
| **δ** | R1 → 10 | 6 | 4 | 4 | 5 | 8 |

## Ranked table (with the math)

Weights: Freq ×.15, Intensity ×.15, WTP ×.15, Gap ×.12, Use ×.11, Solo ×.07, Founder ×.25.

| Rank | ID | Candidate | F | I | P | G | U | S | **Fit** | **Score** | Math |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | **B** | HS off-season athlete plan (parent pays) | 7 | 7 | 8 | 4 | 7 | 7 | 9 | **7.29** | 1.05+1.05+1.20+0.48+0.77+0.49+2.25 |
| 2 | **A** | Ex-athlete league-ready comeback plan | 8 | 6 | 6 | 6 | 8 | 8 | 8 | **7.16** | 1.20+0.90+0.90+0.72+0.88+0.56+2.00 |
| 3 | δ | R1 volunteer youth coach planner | 10 | 6 | 4 | 4 | 5 | 8 | 9 | **6.84** | 1.50+0.90+0.60+0.48+0.55+0.56+2.25 |
| 4 | D | Test-day prep (CPAT / police PFT) | 7 | 9 | 5 | 8 | 6 | 7 | 5 | **6.51** | 1.05+1.35+0.75+0.96+0.66+0.49+1.25 |
| 5 | α | R1 midlife adaptive strength | 8 | 8 | 7 | 4 | 9 | 7 | 3 | **6.16** | 1.20+1.20+1.05+0.48+0.99+0.49+0.75 |
| 6 | C | Football self-scout / tendency reports | 6 | 7 | 5 | 3 | 4 | 4 | 9 | **6.03** | 0.90+1.05+0.75+0.36+0.44+0.28+2.25 |
| 7 | β | R1 GLP-1 off-ramp | 9 | 9 | 5 | 3 | 8 | 6 | 2 | **5.61** | 1.35+1.35+0.75+0.36+0.88+0.42+0.50 |

## Sensitivity check

Same method as Round 1: every score, Founder fit included, was moved randomly by −1, 0 or +1 over 10,000 runs (seed 7).

| ID | % runs ranked #1 | % runs in top 3 |
|---|---|---|
| **B** | 56% | 97% |
| **A** | 36% | 95% |
| δ | 7% | 70% |
| D | 1% | 29% |
| α | <1% | 6% |
| C | <1% | 3% |
| β | 0% | <1% |

**Read.** A and B are the clear top two: each makes the top 3 in ≥95% of runs. **Which one is #1 is close to a coin flip (56/36)**, so Phase 5b competitor work decides it.

## Founder-fit weight test (honesty check)

The founder picked 25%. Here is what happens at other weights, with the other six scaled to fill the rest:

| Founder-fit weight | #1 | #2 | #3 | #4 |
|---|---|---|---|---|
| **0% (Round 1 weights)** | **α 7.25** | D 7.00 | A 6.90 | β 6.85 |
| 10% | A 6.99 | B 6.95 | D 6.81 | α 6.79 |
| 15% | B 7.06 | A 7.05 | D 6.71 | α 6.58 |
| 20% | B 7.18 | A 7.10 | δ 6.70 | D 6.61 |
| **25% (chosen)** | **B 7.29** | **A 7.16** | δ 6.84 | D 6.51 |
| 30% | B 7.40 | A 7.22 | δ 6.98 | D 6.41 |

**Plainly:**
- **On market evidence alone (0% founder fit), α still edges ahead.** On those pure market criteria, A scores 6.90, close behind α at 7.25.
- Even a small founder-fit weight of **10%** flips the lead to A/B.
- The founder fit for A and B isn't a small tilt. It reflects **distribution the founder already has** (teams, parents, gym floor), which was α's #1 bear point in 06. *(2026-12-18: no longer true for B; see the addendum below.)*

## What goes to Phase 5b

1. **B — HS off-season athlete plan.** Parent pays, 13+.
2. **A — Ex-athlete league-ready comeback plan.**
3. **D — Test-day prep.** #4 overall. Picked over δ (#3) because δ was already killed in Round 1 on WTP, with free tools expected and $13/mo resisted; nothing in Round 2 changes that.

**Not advancing:**
- **C (self-scout):** despite top founder fit, it ranks #6. It is a B2B, desktop-first, crowded AI category, and Hudl is adding the feature. If the founder wants it anyway, it's a **side project or service** (selling tendency reports), not this iOS subscription.

**Observation for 5b/6b.** A and B share the same core engine: a sport-specific strength and speed plan **counted back from a season-start date**, with in-season and off-season phases. One product could serve both, with the parent-billed teen as one segment and the adult ex-athlete as another. 05b checks whether Volt already does exactly this.

## Addendum 2026-12-18: no team channel

**What changed.** The founder no longer coaches at a school. B's distribution moves from "own team, parents' groups, other coaches" to **paid micro-influencers**. On this file's founder-fit scale, "Can reach them" runs from 10 (direct, free channels) to 1 (would need paid ads to a cold audience). Paid creators sit in between: the audience is warmer than a cold ad, but the reach is bought.

**Rerun.** Script: [`scripts/score2b.py`](scripts/score2b.py). Same weights, seed and ±1 jitter as above. It also includes A's Gap revision from 05b (6 → 5).

| B's "Can reach them" | B founder fit (mean of 9 / reach / 9) | B score | A score | #1 in sensitivity runs (B / A) | Top 3 (B / A) |
|---|---|---|---|---|---|
| 8 (before) | 8.67 | 7.21 | 7.04 | 56% / 31% | 96% / 91% |
| **5** | **7.67** | **6.96** | 7.04 | 33% / 45% | 87% / 92% |
| **4** | **7.33** | **6.87** | 7.04 | 27% / 49% | 82% / 92% |

Notes:
- The earlier 7.29 used B's founder fit rounded to 9. Unrounded (8.67), it is 7.21. The order is the same either way.
- A's own "Can reach them" (7: gym floor, league) is **not** lowered here. If the founder's PT-gym access also ends, A falls by a similar amount.

**Plainly:**
- **A and B are now a tie.** A leads by 0.08–0.17 points, well inside the ±1 noise. B is still top 3 in 82–87% of runs.
- The founder chose B. That is a legitimate tiebreaker: founder fit is the reason this round exists. But it is a preference, not evidence. Gate 1 (a paid creator test, [07](07-app-concept.md)) has to supply the evidence.
- The "distribution the founder already has" argument in the honesty check above **no longer holds for B**. B's remaining founder edge is knowing the buyer and credibility ("a football coach wrote this").
