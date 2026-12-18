# Phase 8: AI-assisted build plan, with a named check on every AI output

_Written 2026-12-18 for the founder's request: "use AI as much as we can in the building process, but DO NOT CREATE SLOP and ALWAYS CHECK YOUR WORK." It builds on [07-app-concept.md](07-app-concept.md). Only start building after Gates 1 and 2 pass. Revised the same day for the founder's answers in [09](09-founder-answers.md): the founder films the gap drills himself, onboarding asks the sport first, football uses three position groups, and the plan engine is built from signed sessions._

## The rule

**AI drafts. Deterministic code runs. A named check gates every AI output before it reaches a teen or a parent.**

- **No generative AI runs inside the MVP app.** Plans, recaps and cues are fixed content that a person approved, filled in from the athlete's logged data. Nothing can be made up in front of a user.
- **Every check has a pass rule and an owner.** If a check can't be written down, the AI output doesn't ship.

## Where AI is used, and the check on each

| # | AI job | Tool | Named check (pass rule) | Owner |
|---|---|---|---|---|
| 1 | **Write the iOS app** (SwiftUI, StoreKit 2, WidgetKit, the parent-link backend) | Claude Code on the founder's Mac | **Build:** `xcodebuild` succeeds with no errors.<br>**Unit tests (XCTest)** for the plan engine: the countdown from the season date, phase lengths, the in-season switch on the season date, the readiness swap and the validator (row 2). All pass on every change.<br>**Purchases:** tested in Xcode's StoreKit testing for buy, renew, cancel, refund and Ask to Buy.<br>**Screens:** simulator screenshots of every screen, reviewed by the founder.<br>**Review:** `/code-review` before each merge.<br>**TestFlight** with 3–5 pilot families before launch | Founder, with Claude Code |
| 2 | **Draft the program building blocks** (JSON): sessions and progression rules per position group (Skill, Big Skill, Lineman, general athlete) and phase, starting from the plans the founder wrote by hand in the concierge pilot. The engine assembles them into the **48 plan variants** (4 groups/tracks × 3 equipment levels × 4 day options; see [09](09-founder-answers.md#6-scope-sport-first-football-focus-three-position-groups)) | Claude Code | **Schema:** every block validates against a JSON schema.<br>**Youth-rules validator:** the rules below run as unit tests over **every one of the 48 variants across a range of season dates**, and the build fails on any violation.<br>**Sign-off:** each session and rule has `approved_by` and `approved_on` fields, and only signed blocks ship.<br>**Changes** are reviewed as git diffs | Founder signs each block; the certified reviewer co-signs (`reviewed_by`) |
| 3 | **Draft coaching cues** (2–3 per exercise) and the plain-language phase notes for parents | Claude | **Claims lint** in CI. It fails on banned phrases: "prevent injury," "injury-proof," "safe for growth plates," "rehab," "treat," "diagnose," "guaranteed."<br>**Review:** the founder reads each cue while watching its clip and marks it approved | Founder |
| 4 | **Match our exercise list to library clips** | Claude Code | **Review screen:** a debug-only screen plays every mapped clip next to its name, and the founder ticks each one.<br>**Build rule:** the build fails if any exercise in a published template has no approved clip or diagram | Founder |
| 5 | **Draw drill diagrams** for the field drills no library covers (cones, arrows, distances) | Claude Code writes the SwiftUI drawing code from a small JSON per drill. This is deterministic code, **not** generated video | **Snapshot tests** on each diagram.<br>**Founder approval:** each one matches how the founder coaches the drill (distances, cone layout, direction) | Founder |
| 6 | **Sunday parent recap** | Fixed sentence templates filled with logged numbers. AI may help write the templates offline; **no LLM at runtime** | **Snapshot tests** on example weeks: no sessions, every session, a PR week, a missed Test Day.<br>**Claims lint** (row 3).<br>**Numbers** come only from the logged data | Founder |
| 7 | **Landing page, creator briefs, App Store text and screenshots** | Claude | **Claims lint** (row 3), plus: every number on the page traces to a source or to the app itself.<br>**Screenshots** are captured from the real simulator build, not mock-ups.<br>**Creator briefs** include the FTC disclosure requirement ([16 CFR 255.5](https://www.ecfr.gov/current/title-16/section-255.5)) and the banned-claims list. **ASSUMPTION:** check current App Review Guidelines before submitting | Founder |
| 8 | **Privacy policy and terms** | Claude drafts from a **data inventory generated from the code** (every field stored, every network call) | **Match:** the inventory matches the App Store privacy "nutrition label" answers.<br>**Lawyer review before launch** (minors, state teen-privacy and health-data rules; see 06b). **ASSUMPTION:** the cost is unknown; get a quote | Lawyer + founder |
| 9 | **Summarize pilot interviews and feedback** | Claude | **Every claim quotes a parent verbatim, with a date.** The founder checks 100% of the quotes against the notes | Founder |

### What AI is NOT used for (MVP)

- **AI-generated exercise videos.** Teens copy what they see, and AI video still gets joints, bar paths and foot contact wrong. A wrong demo is the fastest way to teach bad form. Licensed, human-checked 3D animations and the founder's own filmed drill clips only (below).
- **AI plan generation at runtime.** Plans come only from signed templates plus the validator. This is the trust wedge against Volt's AI plans ([07](07-app-concept.md)).
- **AI chat** ("can I swap this?"). Later, once the templates are proven, and only with guardrails.
- **Nutrition advice.** Out for minors (06b).

## The youth-training validator (row 2)

These rules come from the NSCA's youth resistance-training position statement ([Faigenbaum et al., NSCA 2009](https://www.nsca.com/globalassets/about/position-statements/position_stand_youth_resistance_training---2009.pdf), Table 1) and the AAP's 2020 clinical report ([Pediatrics 145(6)](https://publications.aap.org/pediatrics/article/145/6/e20201011/76942/Resistance-Training-for-Children-and-Adolescents)). Where a rule is the founder's own choice and not a source rule, it says so.

| ID | Rule the validator enforces | Source |
|---|---|---|
| V1 | Resistance training on **2–3 days a week, not on consecutive days**. A 4th or 5th training day may only be speed, mobility or conditioning | NSCA Table 1: "Begin resistance training 2–3 times per week on nonconsecutive days." The [AAP (2008)](https://publications.aap.org/pediatrics/article/121/4/835/70927/Strength-Training-by-Children-and-Adolescents) says more than 4 times a week "seems to have no additional benefit and may increase the risk for an overuse injury." **Founder decision:** whether experienced athletes get a 4th lift day. The UKSCA table allows 2–4 ([UKSCA 2012](https://cdn.uksca.org.uk/assets/pdfs/UkscaIqPdfs/uksca-position-statement-youth-resistance-training-636830625999752322.pdf)) |
| V2 | **Load goes up by at most 10% per step** | NSCA Table 1: "Increase the resistance gradually (5–10%) as strength improves." The AAP (2020) agrees: "increase weight in 5% to 10% increments" |
| V3 | Strength work: **1–3 sets of 6–15 reps**. Power work: **1–3 sets of 3–6 reps** | NSCA Table 1. **Founder decision:** whether higher tiers use UKSCA's "experienced" ranges (2–4 × 5–8) |
| V4 | **Every session opens with a 5–10 minute dynamic warm-up** | NSCA Table 1 |
| V5 | **Beginners start light, technique first.** A new barbell lift gets 2 weeks of light technique sets | NSCA: begin "with relatively light loads and always focus on the correct exercise technique." The 2-week length is a **founder decision** |
| V6 | **No 1RM or max-out tests anywhere** (Test Day uses field tests only) | NSCA: "unsupervised and improper 1RM testing… should not be performed by children or adolescents under any circumstances" |
| V7 | **No sets to failure** | [Singapore NYSI consensus (2021)](https://www.nysi.org.sg/qql/slot/u736/S%26C/Recommended%20Guidelines%20-%20Consensus%20Statement%20on%20SC%20for%20Youth%20Athletes.pdf): "Training to muscular failure for youth athletes is discouraged." That is a lower-authority source than the NSCA, so treat this as a coaching choice |
| V8 | **At least 48 hours between resistance sessions** | NSCA: 2–3 sessions a week on nonconsecutive days "will allow for adequate recovery between sessions (48-72 hours between sessions)" |
| V9 | **In-season: 1–2 resistance sessions a week** | NSCA: once-a-week training "maybe [sic] effective in retaining the strength gains" |
| V10 | At least one full rest day a week | **ASSUMPTION: founder rule**, not from a source |

### The honest gap: supervision

The NSCA says "all training sessions should be supervised by a qualified adult." The AAP (2020) asks for "real-time feedback" from qualified instructors. **An app is not that.** This is the strongest version of the "teens need a human" objection (06b bear point 2).

What the app does about it (mitigations, not a fix):
1. **Bodyweight and dumbbell by default** for anyone in their first year of training.
2. Barbell lifts only when the athlete says an adult will be present; otherwise the engine swaps them out (S3 below).
3. The coach form-check add-on is on the later list ([07](07-app-concept.md)).
4. **No marketing line may say the app replaces a coach.**

The parent should be told this plainly in onboarding.

## Safety protocol (S1–S9), enforced in the app

_Added 2026-12-18 at the founder's request. The validator (V1–V10) checks the **plans**; this protocol checks **the athlete's situation before and during training**. Each rule is code with a test, not just a screen of text._

**What it is and isn't.** It lowers risk and documents that the business took reasonable care. It does **not** pay for a lawyer if a family sues; only insurance does that ([09](09-founder-answers.md#2-liability-insurance-terms-and-a-safety-protocol)). In app copy, call it "**training guardrails**" or "how we keep training conservative," never "safe" or "safety-certified" (the claims lint, row 3).

| # | Rule | Source or basis | Check |
|---|---|---|---|
| S1 | **Parent clearance before the first session.** The parent confirms two yes/no items: the athlete has a **current sports physical** and **no doctor's restriction** on training. Anything other than "yes, yes" → no workouts unlock; the app says to get cleared first. Store only the two answers and the date, no medical details | Most state high school athletic associations require an annual preparticipation physical ([AAFP, 2021](https://www.aafp.org/afp/2021/0501/p539)); for example Pennsylvania's PIAA ([PA Dept. of Education](https://www.pa.gov/agencies/education/resources/policies-acts-and-laws/basic-education-circulars-becs/purdons-statutes/health-record-and-questionnaire-sports-pre-participation-and-recertification-forms)). So most families already have one. **Not the PAR-Q+:** its owners forbid putting it in electronic forms without written consent ([eparmedx.com](https://eparmedx.com/print-versions-of-par-q)) | Unit test: no session unlocks without both "yes" answers from the linked parent account. Re-asked every 12 months |
| S2 | **Stop signs before every session and on the rest timer:** stop and tell a parent for chest pain, dizziness or fainting, trouble breathing, or pain in a joint or bone (not normal muscle soreness). See a doctor before training again. **The app never says what the problem might be** | The red flags mirror the PAR-Q+ screening questions on chest pain and dizziness or loss of consciousness ([PMC table](https://pmc.ncbi.nlm.nih.gov/articles/PMC12582918)); the wording is ours, not the PAR-Q+'s | Snapshot test: the stop-signs card shows on every session start; claims lint passes |
| S3 | **Barbell lifts need an adult present.** Setup asks: "Will an adult (parent or coach) be there when you lift?" If no, the engine swaps barbell lifts for dumbbell or bodyweight versions | NSCA 2009 recommends qualified adult supervision for youth resistance training; the app can't supervise ([08, supervision gap](#the-honest-gap-supervision)). The swap rule is a **founder decision** | Unit test: with "no adult," no generated session contains a barbell lift, for all 48 variants |
| S4 | **Technique before load.** A new lift shows its demo and cues before the first set; light technique sets for 2 weeks (V5) | NSCA 2009 (V5) | Existing validator test |
| S5 | **No max testing, no sets to failure** | V6 and V7 | Existing validator test |
| S6 | **Heat and hydration.** Every outdoor sprint and conditioning session shows a short heat and water reminder. **No temperature cutoff and no weather data** (founder decision 2026-12-18): the app never decides whether it is too hot; it reminds every time. Draft copy, adapted from the CDC: "Hot out? Train early or late in the day. Drink water before you're thirsty. If you feel faint or weak, stop, get somewhere cool, and tell a parent." | CDC, [Heat and Athletes](https://www.cdc.gov/heat-health/risk-factors/heat-and-athletes.html) (page dated 2024-06-25): "Schedule workouts and practices earlier or later in the day"; "Drink more water than usual, and don't wait until you're thirsty"; "If you feel faint or weak, STOP all activity and get to a cool place." The certified reviewer approves the final wording | Snapshot test: every outdoor session in all 48 variants shows the reminder |
| S7 | **Readiness check** swaps a hard day for a lighter one (feature 4) | Existing | Existing unit test |
| S8 | **"I got hurt" button** on every session. It ends the session, **pauses the plan**, notifies the linked parent, and shows "see a doctor before training again." Only the parent can resume. No rehab or "work around it" advice | General wellness only (06b); no diagnosis or treatment | Unit test: after a report, no session unlocks until the parent resumes. **ASSUMPTION (privacy):** an injury flag is health-adjacent data; store only the flag and the date, and include it in the lawyer review |
| S9 | **Who wrote and reviewed it.** Each plan shows the coach who wrote it and the certified reviewer, by name and credential, stated exactly | FTC truthful-advertising rules; [09](09-founder-answers.md#1-credibility-real-but-say-exactly-whats-true) | Every signed session has `approved_by` (founder) and `reviewed_by` (certified reviewer) |

## Exercise demos: licensed library, founder films the gaps

No studio filming and no AI-generated video. The licensed 3D library covers the gym lifts; the founder films the football drills the libraries miss ([09](09-founder-answers.md#7-filming-the-17-gap-drills-himself)).

### Vendors, checked on their own pages (2026-12-18)

The earlier comparison came from MoveKit's own blog, which is vendor-written. Every row below was re-checked on the vendor's own site. Where a page couldn't be checked, it says so.

| Vendor | Price | License (from the vendor's own page) | Use it for |
|---|---|---|---|
| **CrossFitOS** ([API page](https://crossfitos.com/exercise-api)) | **Free**. Optional branding $80/yr or $400 lifetime (20% off until Dec 31) | **CC BY-SA 4.0**: commercial use OK; credit CrossFitOS where the clips appear or on a credits screen; adaptations must use the same license. Per key: 5,000 API calls and 50,000 clips a day. Media links expire daily (store IDs, refetch). Claims 624 exercises; its sitemap lists 506 | **Prototype and concierge pilot** |
| **MoveKit** ([pricing](https://movekit.com/pricing), [licensing](https://movekit.com/licensing)) | $4.99 a clip, or packs: Starter 175 for $199, Home 384 for $269, Gym 474 for $329, **Complete 697 for $399** (one-time) | **Permanent commercial license**, no revenue caps; **no attribution** (per its exercise pages); 12 months of new releases. You may not train AI models on the clips. Sled push is only in Complete | **Launch** |
| GymVisual ([price rules](https://www.gymvisual.com/content/6-pricing)) | Videos $10 each (1–4), $6 each (5+) | **Not checked** | Single-clip fallback |
| Exercise Animatic ([license](https://www.exerciseanimatic.com/license)) | **Unverified.** The pricing page returned 404 on 2026-12-18; the "$1/clip" figure comes only from MoveKit's blog | Lifetime non-exclusive commercial license; apps allowed | Fallback, after confirming the price |
| Trainaq ([page](https://trainaq.com/exercise-videos)) | $299 one-time for 563 exercises (male) | Lifetime; no credit needed; no AI training | Alternative pack; **catalogue not checked** |
| MoveLoops ([page](https://moveloops.com/)) | Custom clips **$59 each, 10 for $449**, delivered in 48–72 h; full library of 426 for $549 | Perpetual commercial license, 1 brand | **Fallback** if founder filming doesn't happen |

**Style risk.** Clips from different vendors look different (character, lighting, background). **ASSUMPTION:** pick one main library for launch and fill gaps with diagrams, or with custom clips in matching style. MoveKit takes custom requests by contact; no price is published.

### Coverage of a draft football list

The full table is in [08a-exercise-coverage.md](08a-exercise-coverage.md). It is a draft list of **78 moves** for the founder to edit.

| Group | Moves | CrossFitOS | MoveKit (lower bound) | Either |
|---|---|---|---|---|
| Warm-up | 9 | 4 | 4 | 5 |
| **Speed & agility** | 8 | **0** | **1** | **1** |
| Plyometrics | 8 | 5 | 5 | 6 |
| Power (med ball, Olympic, swings) | 9 | 5 | 4 | 5 |
| Lower body | 15 | 12 | 15 | 15 |
| Upper body | 17 | 17 | 16 | 17 |
| Core | 7 | 6 | 6 | 7 |
| Conditioning | 5 | 5 | 5 | 5 |
| **Total** | **78** | **54 (69%)** | **≥56 (72%)** | **61 (78%)** |

**How to read the MoveKit column.** The MoveKit fetch was cut off at 495 of its 697 exercises, and 16 moves weren't checked. So its count is a lower bound. CrossFitOS's count may also be low: the sitemap lists 506 of the 624 exercises it claims.

**Plainly: the gym lifts are covered, and the football-specific part isn't.**
- 17 moves have no clip in either library:
  - **Speed and agility (7):** A-skip, B-skip, wall drive, falling start, acceleration sprint, pro-agility 5-10-5, backpedal.
  - **Footwork warm-ups (4):** lateral shuffle, carioca, butt kicks, world's greatest stretch.
  - **Plyometrics (2):** single-leg hop, snap-down.
  - **Power (4):** three med-ball throws and the trap-bar jump.
- These are the moves a football parent will notice first.

**Plan for the gaps (cheapest first):**
1. **Agility patterns** (shuffle, carioca, backpedal, 5-10-5, sprints) → **coded cone-and-arrow diagrams** plus cues (row 5). Cost: $0. For these drills the pattern matters more than the body animation.
2. **Swap for a covered move** where the training goal is the same. The founder decides each one; for example, trap-bar jump → squat jump, and world's greatest stretch → leg swings + 90/90.
3. **The founder films the technique drills** that need a body (A-skip, B-skip, wall drive, falling start, med-ball throws, snap-down, and any agility drill he prefers on video): about 10–17 short clips, $0 cash.
   - On camera: the founder or another consenting adult, **never minors**.
   - One consistent setup: same spot, side and front angles, 5–10-second loops, no music, logos or school marks.
   - AI may trim, stabilize, color-match and remove backgrounds. It **never changes the movement**.
   - Labeled "Coach drill" in the app. Real video next to 3D animation looks different; accept it.
   - Fallback: MoveLoops custom clips ($449 for 10, its own page).
- **Check:** a **second qualified reviewer**, the certified reviewer (the founder's fiancée, a certified personal trainer; [09](09-founder-answers.md#1-credibility-real-but-say-exactly-whats-true)), reviews every filmed clip before it ships, and it goes through the same review screen as library clips (row 4).

## One-time costs before launch

| Item | Cost | Source |
|---|---|---|
| Apple Developer Program | $99/yr | [Apple](https://developer.apple.com/programs/) |
| MoveKit Complete pack | $399 | [MoveKit pricing](https://movekit.com/pricing) |
| Gap drills | $0 cash: diagrams, swaps and founder-filmed clips. Fallback about $449 (10 custom clips) | [MoveLoops](https://moveloops.com/) |
| Liability insurance (not legally required; recommended before the concierge pilot) | $159–$250/yr for a trainer policy (Insurance Canopy, Insure Fitness Group, K&K). **ASSUMPTION:** a subscription app may need a different policy; get a broker's written answer | [09](09-founder-answers.md#insurance) |
| Certified reviewer | $0 cash: the founder's fiancée, a certified personal trainer (the founder decided not to take the CSCS) | [09](09-founder-answers.md#1-credibility-real-but-say-exactly-whats-true) |
| Google Play (only if Android is added later) | $25 one-time | [Play Console Help](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) |
| Lawyer review (privacy, terms, parent acceptance, minors) | **ASSUMPTION:** unknown; get 2 quotes. Needed **before Gate 1**, which gives away a free plan | [09](09-founder-answers.md#2-liability-insurance-terms-and-a-safety-protocol) |
| Gate 1 creator test | $1,500, plus ≤$1,000 if retested | [07](07-app-concept.md) |
| Backend hosting | **ASSUMPTION:** a free tier at pilot scale; check the provider's current limits | — |

## Timeline

**ASSUMPTION:** this is a judgment, not an estimate from code.

| Weeks | What | Output that the next step needs |
|---|---|---|
| 1–3 | Gate 1: landing page + paid creator test | Go/kill on demand |
| 0 (before Gate 1) | Privacy policy and pre-order refund terms (required); lawyer-drafted terms and parent acceptance (recommended). Insurance recommended before the concierge; without it, Gate 1's lead magnet has no workouts | Legal basics for taking emails and money |
| 4–12 | Gate 2: concierge pilot, **capped at 15 athletes** (≈5 h/week at 20 min each; see [09](09-founder-answers.md#3-time-10-hours-a-week-sets-the-size-of-every-step)) | The hand-written plans that become the **first templates**, plus retention signal |
| 4–12 (in parallel, no app code) | AI drafts the template JSON, validator rules, cues and diagram specs from the concierge plans | Signed templates, a validator test suite |
| 13–20 | Claude Code builds the MVP (row 1) | A TestFlight build |
| 19–22 | TestFlight with 3–5 pilot families | Launch fixes |

**Why 6–10 build weeks instead of the earlier 10–14:**
- There is no studio filming; the founder films about 10–17 short drill clips himself (about 2 half-days, **ASSUMPTION**).
- The templates exist before coding starts.
- Claude Code writes most of the code.

**The real bottleneck is the founder's review time.** Every row in the check table needs the founder, who has about **10 hours a week** ([09](09-founder-answers.md#3-time-10-hours-a-week-sets-the-size-of-every-step)). If review slips, the timeline slips; don't skip the checks to save time. Starting Gate 1 in January 2027 puts TestFlight around June and launch around July 2027, the tail of the football off-season. The first full off-season sold through the app is 2027–28.
