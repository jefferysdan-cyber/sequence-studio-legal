# Phase 6 — The Pick, the Bear Case, and Go/No-Go

*Written 2026-12-18. Built on `04-scoring.md` (rubric) and `05-competitors.md` (market and prices). Thresholds marked **ASSUMPTION** are my own targets, not industry benchmarks.*

## Verdict in one paragraph

**Pick #1: cluster α. This is a strength app for women 40+ in perimenopause or menopause that adjusts today's session to how her body feels, and proves she is getting stronger.** It covers the pains N3-B (programs don't adapt to recovery or joint pain) and N3-A (choice paralysis).

**Decision: CONDITIONAL GO.** Do not build the full app yet. Run a 6-week validation, spending under $500, with hard kill criteria (below). The pain, the willingness to pay and the daily use are the strongest in this research. The *feature* is no longer a moat, because at least 8 apps shipped it in 2026. The open question is distribution, not product.

**Runner-up: cluster β (the GLP-1 off-ramp).** **Dropped: cluster γ.** Pep Strength now gives γ's core idea away free.

---

## 1. Why α is #1

| Evidence | Source |
|---|---|
| Highest score in the rubric, even after cutting its Competition gap from 7 to 4: **7.25**, against the next cluster β at 6.85 | 04 + 05 re-score |
| Was #1 in 52% of the sensitivity runs and top-3 in 90% *before* the re-score. The re-score widened its lead | 04 |
| **Proven willingness to pay at a high level.** Competitors charge $28.99–$55.99/mo: Evlo $55.99/mo, LADDER PRO $179.99/yr, Menovation $199.99/yr. GLP-1 apps charge $40–$60/yr | 05 |
| **Daily-use pain.** A bad night, sore joints or a hot flash change *today's* workout. That makes daily opens natural (Usage = 9) | 03 quotes |
| **The incumbents leave the gap.** LADDER (236K ratings, #6 Health & Fitness), Fitbod (293K) and EvolveYou (20K) take no symptom or recovery input. Evlo is joint-friendly but uses fixed classes | 05 |
| **The new entrants have not won.** Attune has 0 ratings, Second Spring is pre-launch, Maren is UK-first, and most others have no App Store traction we could find | 05 |
| **Incumbents give away trust.** Fitbod, EvolveYou, Noom, MeAgain and Pep all have recent "charged after cancelling" or fake-trial complaints | 05 |

## 2. The skeptical investor case against α (argued in full)

> "I'd pass. Here's why."

1. **"You're 8th to market with a feature, not a company."** Maren, Polaris, Attune, Second Spring, Phaes, Atunelle, Wild.AI and Reign all ship "morning check-in → adjusted session" for this exact woman. They launched in 2026, mostly with AI-assisted builds. If you can build it in 8 weeks, so can the next 10 people. *Severity: high.*
2. **"Distribution is the whole game, and you have none in this market."** The α apps with traction are creator-led. Menovation launched to the "Muscles and Menopause" audience and got 258 ratings. LADDER has its coaches, Evlo its DPT brand, Strength by Mari its creator. As far as this brief shows, the founder's network is in college sports, football coaching and a personal-training gym, not among women 40+. *Founder-market fit is weak.* *Severity: high.*
3. **"LADDER can kill you in a sprint."** LADDER is #6 in Health & Fitness, already has "edit workout" and weekly plans, and has peri users in its own subreddit asking for this. A "how are you feeling today?" slider is a small feature for them. *Severity: medium.* LADDER's model is coach-scripted team programs, and per-user auto-adaptation cuts against that, but that's my read (ASSUMPTION).
4. **"You haven't proven adaptation is what they pay for."** Evlo charges $55.99/mo for *fixed* classes. The draw may be **trust in the teacher** (Doctors of Physical Therapy) and community, not an algorithm. If so, a solo builder's algorithm can't command that price. *Severity: medium-high. This is the riskiest assumption.*
5. **"Zero-rating entrants are a demand warning, not an opportunity."** Eight apps launched and none broke out. Either the market is too early, or women 40+ don't search the App Store for this. Either way, cheap paid acquisition isn't proven. *Severity: medium.*
6. **"Health-claim risk."** The product reacts to symptoms such as joint pain, hot flashes and sleep. One careless line ("reduces menopause symptoms", "safe for your joints") turns a wellness app into a claims problem, and symptom data invites privacy scrutiny. *Severity: manageable if designed in from day one (see §5).*
7. **"Fitness subscriptions churn."** Even with a daily-use pain, retention past month 3 is unproven for this niche. I have no verified retention data for these competitors (ASSUMPTION: churn is high, as is commonly reported for the category).

### Rebuttal: what survives the bear case

- Points 1 and 5 cut both ways. **Nobody owns the space yet.** The market is crowded with launches, not with winners.
- Point 2 is real. It is why the decision is *conditional*. The validation plan below tests distribution **first**, before any code.
- Point 4 is tested directly by the concierge test (§4), which compares "adapted session" with "the same plan, unadapted."
- The founder's real edge is **coaching skill**: programming, progressions, the patience of someone who has trained beginners. That's useful but not unique (ASSUMPTION: no credential is given in the brief, such as NSCA or NASM). A possible distribution wedge, **not yet evidenced by this research**, uses the founder's gym and trainer network:
  - Personal trainers already have midlife women clients who need structure *between* sessions.
  - "The app your trainer gives you for the days you train alone" could be a lower-cost acquisition channel than paid ads or becoming a creator.
  - This is a hypothesis to test, not a finding.

## 3. Go/No-Go

**CONDITIONAL GO. Three gates must pass before the full MVP build. If any gate fails, stop or pivot.**

### Gate 1: Demand and distribution (weeks 1–3, budget ≤ $300)
- Build a landing page with one promise ("strength training that adjusts to how your body feels today, for women 40+") and a waitlist.
- Get traffic from three channels so you learn which one works:
  - (a) organic short-form posts in the founder's voice
  - (b) 2–3 trainers or creators who serve women 40+
  - (c) ≤ $300 in paid social
- **Kill if** there are fewer than **150 waitlist signups in 3 weeks** *(ASSUMPTION threshold)*.
- **Kill if** fewer than **10 people pay a $10 refundable "founding member" deposit** *(ASSUMPTION threshold)*.
- **Watch:** if channel (b) beats (c) on cost per signup, the trainer/creator distribution thesis has early support.

### Gate 2: Concierge value test (weeks 3–6, no app)
- Run 15–20 women from the waitlist through a 3-week plan delivered by text or form. They do a daily 30-second check-in (sleep, energy, soreness or joints, time available), and the founder adjusts the session by hand.
- Run half of them for the first 10 days on the *same plan unadapted*, to test bear point #4.
- **Kill if** fewer than **60% complete ≥ 3 check-ins a week** through week 3 *(ASSUMPTION threshold)*.
- **Kill if** fewer than **40% would be "very disappointed" to lose it.** This is the Sean Ellis product-market-fit survey question; 40% is his commonly cited cut-off.
- **Pivot signal:** if the unadapted group is just as satisfied, adaptation isn't the product. Re-center on "a plan made for my stage" (N3-A) plus progress proof.

### Gate 3: Paid MVP (after the build, first 100 trials)
- **Kill or rethink if** trial-to-paid is below **20%** *(ASSUMPTION threshold)*.
- **Kill or rethink if** month-2 renewal of paid users is below **60%** *(ASSUMPTION threshold)*.
- **Kill or rethink if** the weekly active rate among paid users is below **50%** in month 2 *(ASSUMPTION threshold)*.

### Standing kill trigger
- If **LADDER or Fitbod ships daily symptom- or recovery-based session adjustment** before Gate 3, re-assess within one week. Continue only if Gate 2 showed that the founder's trainer channel or coaching quality, not the feature, drove retention.

## 4. Runner-up: β, the GLP-1 off-ramp (revised score 6.85)

- **Why it's #2:** the stakes are the highest of any pain here. Regain after stopping is the fear in the Phase 3 quotes. The number of people stopping GLP-1s keeps rising. No off-ramp app has won yet.
- **Why it's not #1:**
  - Demand for an *app* is unproven: every dedicated off-ramp app has 0–1 ratings, while trackers have 40K+.
  - Willingness to pay is low: $40–$60/yr, and "I pay enough for my meds."
  - Noom, WW and telehealth programs bundle maintenance.
  - Medical adjacency is heavier (taper questions, below).
- **When to switch to it:** if α fails Gate 1 on *demand*, not on distribution, run the same Gate 1 landing test for β. Cost: one more week and ≤ $300.

**Dropped: γ (GLP-1 on-drug strength).** Pep Strength (Sept 2026) is free and plans strength sessions around the shot day. Noom includes Muscle Defense™. A paid standalone product can't compete with free inside the tracker people already use.

## 5. Regulatory flags (for whichever product moves forward)

*Not legal advice. Have counsel review before launch.*

| Item | α (midlife strength) | β (off-ramp) |
|---|---|---|
| **FDA** | Low risk if positioned as **general wellness**: exercise planning, no claims to diagnose, treat or relieve menopause symptoms. Check-in inputs adjust *exercise volume only*. Never output "this symptom means X." **Flag for review:** any marketing copy that mentions symptom relief | **Higher risk.** It must **never suggest, time or change a medication dose.** All new entrants say the same (GLP-Done: "never suggests a dose"). **Flag for review:** any taper feature, and any "regain-risk score" that might read as clinical prediction |
| **HIPAA** | A direct-to-consumer app is generally not a HIPAA covered entity. HIPAA can apply if the app is offered **on behalf of** a provider or clinic. **Flag:** the trainer channel is fine; a clinic or physician channel needs review | Same. Higher chance of clinic partnerships, so more likely to trigger review |
| **FTC (privacy)** | Symptom and cycle data is consumer health data. The FTC's Health Breach Notification Rule and state laws (e.g., Washington's My Health My Data Act) may apply. **Flag:** minimal data, no ad-SDK sharing of health data, clear consent | Same, plus medication data |
| **Billing** | Follow App Store subscription rules. Cancelling should be one tap. Make trials honest. Competitors are being hit with "charged after cancelling" complaints | Same |

## 6. What Phase 7 would design (if approved)

Here is the α concept I'd write up. *I have not written it yet; I'm waiting for your approval.*

- **Core loop:** a 30-second morning check-in leads to today's session: full, shortened, or a joint-friendly swap. You log sets. A weekly "you're getting stronger" proof shows strength numbers and consistency, not weight.
- **Free tier:** a 4-week starter plan plus the daily check-in. **Paid:** adaptive programming that keeps going, progress proof, and exercise swaps.
- **Price to test:** about $14.99/mo or $89.99/yr *(ASSUMPTION)*. That sits between Fitbod or Caliber and LADDER or Menovation.
- **Built for distribution from day one:** trainer or creator referral codes and a "your trainer's plan" mode. This depends on Gate 1 results.
- **Honest billing as a feature:** reminder before the trial ends, one-tap cancel.
