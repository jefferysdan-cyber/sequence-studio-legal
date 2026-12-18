# Founder answers: what they change

_Written 2026-12-18. The founder answered seven follow-up questions. This file records the answers, checks what each one means against sources, and lists what changed in [07](07-app-concept.md), [08](08-ai-build-plan.md), [00](00-summary.md) and `CLAUDE.md`. Anything not verified is labeled **ASSUMPTION**. None of this is legal advice._

## The answers

| # | Question | Founder's answer |
|---|---|---|
| 1 | Certification? | Not certified. **Former D1 FBS college football coach at Temple University** |
| 2 | Liability setup? | Has an LLC (Jefferys Ventures LLC). **No insurance, no parent waiver yet** |
| 3 | Time and launch timing | Pursuing his own business, so not a lot of time. A **summer** launch is fine |
| 4 | Creators you know? | None off the top of his head. Knows a former Temple player with about 175K Instagram followers (per the founder; not verified) |
| 5 | Android parents? | Unsure: "how difficult is it to make it iOS and Android compliant?" |
| 6 | Scope | **Ask the sport first** ("for every athlete with a football focus"), then position, filtered into **Skill, Big Skill, Lineman** |
| 7 | Time and money (about 10 h/week and the upfront costs) | Yes |

**Follow-up answers (same day):** price → **$14.99/mo + $59.99/yr**; QB and DE → **Big Skill**; K/P → **Skill**. The founder also asked whether he needs to be certified (answered in section 1). If Gate 1 fails: **revisit then** (no decision now).

## 1. Credibility: real, but say exactly what's true

**What it helps.**
- A former D1 FBS coach is a stronger name behind the plans than "a football coach." It helps the landing page, creator briefs and the parent's question "who wrote this?"
- It doesn't change distribution. B's founder-fit score dropped because there's no team channel ([04b addendum](04b-scoring.md#addendum-2026-12-18-no-team-channel)), and that's still true.

**What it doesn't cover.**
- The founder holds no strength certification. The NSCA's youth position statement calls for "qualified" supervision, and parents and reviewers often look for a CSCS.
- **CSCS requirements** ([NSCA Certification Handbook](https://www.nsca.com/globalassets/certification/certification-pdfs/nsca-certification-handbook.pdf), effective 2026-07-01):
  - a bachelor's degree or higher from an accredited institution;
  - current CPR/AED;
  - passing both exam sections.
- **CSCS exam fee:** $340 for NSCA members, $475 for non-members (same handbook).
- The handbook says a stricter rule starts January 1, 2030: a degree from a CASCE-accredited program. A secondary source says the NSCA moved that date to 2036 on 2026-10-29 ([Engram Kinetics](https://www.engramkinetics.com/blog/which-nsca-certification), 2026-11-06; not checked on the NSCA's site). Either way, the current rule applies today.
- **ASSUMPTION:** as a sports management grad student, the founder already holds a bachelor's degree, so he is eligible now.

**Is certification legally required? No, as far as we found.**
- There is **no US license for personal trainers or strength coaches**; a certification is a private credential, not a government license ([BusinessLicenseGuide](https://businesslicenseguide.com/business-types-personal-trainer/), updated 2026-10-22).
- D.C. was the one place that once wrote trainer registration into law, and it repealed it effective July 19, 2024 ([D.C. Code § 3-1209.08](https://code.dccouncil.gov/us/dc/council/code/sections/3-1209.08), "Repealed"). Florida says personal trainers no longer register under its Health Studio Act ([FDACS](https://www.fdacs.gov/Business-Services/Health-Studios/I-am-a-personal-trainer.-Do-I-need-to-register)).
- **What is licensed:** *athletic trainers* (injury care; for example New York from 2025-12-22) and clinical exercise physiologists (Louisiana). So never call yourself an "athletic trainer," and never assess or rehab an injury: the app already bans that.
- **Where it still matters (not law):**
  - **Trust and marketing.** Volt's App Store page says "Built by CSCS-certified coaches" ([05b](05b-competitors.md)). A parent comparing the two will see that line.
  - **Insurance.** It's available without one, at a higher price: K&K charges $250/yr non-certified vs $199 certified for $1M; Insure Fitness Group says "No Specific Certification Required" (section 2).
  - **The NSCA's youth guidance** asks for "qualified" supervision. A certified reviewer makes the "follows NSCA guidelines" note on the parent view more credible.
- **ASSUMPTION (legal):** this is from secondary surveys plus the D.C. and Florida pages, not a 50-state legal review; include it in the lawyer review.

**Decided 2026-12-18: the founder won't get certified. His fiancée, a certified personal trainer, is the reviewer.**
- She reviews and co-signs the sessions and the filmed drill clips (`reviewed_by` in [08](08-ai-build-plan.md#safety-protocol-s1s9-enforced-in-the-app), S9).
- **Check her credential first:** which certification, whether it's NCCA-accredited (a fact-checked guide names ACE, NASM, ACSM and NSCA as NCCA-accredited certifiers, [PersonalTrainerEDU](https://www.personaltraineredu.org/district-of-columbia/); confirm hers in the NCCA directory), and that it's current.
- **Honest limit:** a personal-trainer certification is a general-population credential. The athlete-specific one is the CSCS, which Volt advertises. A parent who compares the two will notice. Describe her credential exactly ("reviewed by a certified personal trainer"), never as "certified strength coach."
- **ASSUMPTION (legal):** put her role in a short written agreement with the LLC. Her own trainer insurance likely doesn't cover the app (K&K excludes material the public can access; section 2).

**Claims rules for the founder's bio:**
- Say exactly what's true and checkable: title, school, years. Never "certified" until he is.
- FTC rules on truthful advertising apply to the founder's own claims too, not just creators'.
- **ASSUMPTION (legal):** naming Temple factually in a bio is ordinary. Using Temple logos, colors or anything that suggests Temple endorses the app needs the university's permission. Keep it to text.

## 2. Liability: insurance, terms and a safety protocol

**Founder's position (2026-12-18):** "not sure if I actually need to get insurance … since this is just a tool helping them and they are working out on their own." He asked for a safety protocol instead.

**Is insurance legally required? No.** No law we found requires liability insurance for a fitness app or a trainer. It's a business decision, and the founder's to make.

**The honest case for it anyway:**
- "They work out on their own" cuts the other way. With no coach in the room, **the app's instructions are the only guidance**, and that's what a claim would be about. A law firm's consumer guide lists the questions: did the app give "misleading or incomplete guidance," "fail to warn about risks," or have "bugs or design flaws that led to harmful prompts"? ([KMA Law](https://www.kma-law.com/blog/2025/08/can-you-sue-over-a-harmful-fitness-app), 2025-08-01).
- The users are **minors**, and a parent's waiver may not bind a minor's claim (below).
- We **did not find** a documented lawsuit against a workout-app maker in this search. That's not evidence it doesn't happen. **ASSUMPTION:** defending even a weak claim costs far more than a $159–$250/yr policy.
- The safety protocol ([08, S1–S9](08-ai-build-plan.md#safety-protocol-s1s9-enforced-in-the-app)) lowers the chance of an injury and shows reasonable care. It **doesn't pay for a defense**; only insurance does.

**Recommendation:**
- **Buy cover before the concierge pilot**, the first time paying teens train on the founder's plans. Ask the broker whether the fiancée's certification lowers the premium.
- **If there's no insurance yet at Gate 1:** the lead magnet must **not** contain workouts. Replace "free 2-week plan" with a sample plan **timeline** (phases and dates, no exercises) or a parent checklist ("how to judge an off-season program"). That keeps Gate 1 free of training material.
- **Not optional either way:** a privacy policy (Apple requires one, Guideline 5.1.1(i)) and clear pre-order refund terms, because Gate 1 takes money.

The LLC exists, but an LLC alone doesn't cover an injury claim. **ASSUMPTION (legal):** it protects personal assets only if the business really runs through it (separate bank account, contracts in the LLC's name).

### Insurance

Published prices from the insurers' own pages:

| Insurer | Price | Limits | Online or recorded content | Source |
|---|---|---|---|---|
| Insurance Canopy | **$159/yr** (or $15/mo) | Up to $3M (the page's layout is ambiguous on per-occurrence vs aggregate; secondary sources read it both ways, so check the policy) | "covers personal trainers who teach live online classes or offer pre-recorded training sessions" | [insurancecanopy.com](https://insurancecanopy.com/personal-trainer-insurance), read 2026-12-18 |
| Insure Fitness Group | **$189/yr** | $1M / $3M | Online programming covered; "No Specific Certification Required for Coverage" | [insurefitness.com](https://insurefitness.com/online-trainer-insurance), checked 2026-12-18 (search excerpt) |
| K&K (fitness instructor program) | **$250/yr non-certified** vs $199 certified ($1M) | $1M–$5M | "Coverage does not extend to any training material that is accessible to the general public" | [K&K enrollment form, 12/2026–6/2027](https://www.kandkinsurance.com/getmedia/fd17698a-4b5c-4d3a-9440-56a4de8b61e0/1021-Fitness-Inst-12-2026-till-6-30-27.pdf) |

**The honest problem:**
- These are personal-trainer policies, and K&K explicitly excludes material the public can access.
- **No policy page we read says it covers a software app sold by subscription to the public.** An app is closer to a product than to a training session.
- **ASSUMPTION:** at launch, the app may need a different policy, such as product liability or tech errors-and-omissions.
- **Action:** get a written answer from a broker on whether the policy covers a subscription app, and buy cover before the landing page gives away the free 2-week plan. That plan is training material too.

### Parent waiver: collect it, but don't rely on it

Whether a parent can sign away a *child's* injury claim depends on the state, and the answer is often "no" or "unsettled."

- **One survey** ([SafeAthlete](https://safeathlete.org/parental-waiver-enforceability-by-state), 2026-11-12) counts:
  - 7 states that enforce it (Alaska, Colorado and Oregon by statute; California, Maryland, Massachusetts and New Mexico by appellate decision);
  - 14 that refuse it;
  - 6 that enforce it only in limited settings;
  - 23 states plus D.C. that are unsettled.
- **A second survey disagrees on some states.** It counts 15 refusals, including Pennsylvania, where it says a parent's signature "releases the parent's own claims only" ([Waiver.com](https://www.waiver.com/guides/liability-waivers-for-minors), 2026-09-20). SafeAthlete lists Pennsylvania as unsettled.
- Both are secondary sources. **The app sells to families in every state, so the waiver's strength will vary by user anyway.**

**What actually protects the business (ASSUMPTION, confirm with a lawyer):**
1. Insurance.
2. Conservative programming the validator enforces (V1–V10 in [08](08-ai-build-plan.md#the-youth-training-validator-row-2), no max testing), plus the safety protocol (S1–S9 in [08](08-ai-build-plan.md#safety-protocol-s1s9-enforced-in-the-app)).
3. Clear terms and an assumption-of-risk notice the parent accepts.
4. No injury or safety claims.

Still collect the parent's acceptance. It can bind the parent's own claims in some states, and it shows the parent was told the risks.

**Action:** a lawyer drafts the terms of service, the parent acceptance and the privacy policy. Recommended before Gate 1 because it takes money; at minimum, the privacy policy and refund terms must exist then.

## 3. Time: ~10 hours a week sets the size of every step

The founder's time is the bottleneck. 08 already said so; here are the numbers.

- **Concierge pilot:**
  - The Gate 2 target is **≤20 minutes per athlete per week** ([07](07-app-concept.md#validation-before-building-from-the-06b-gates-made-concrete)).
  - At the Gate 1 "go" level of **30** families, that's **10 h/week**, all of the founder's time, with none left for template sign-off or the build.
  - **Change:** cap the concierge at **15 athletes** (about 5 h/week). Founding families past the first 15 get the written plan and the Sunday email, but no weekly video review. Or offer them a refund.
- **Template sign-off:** sport-first onboarding (section 5) multiplies the number of plans to review. The engine has to be built from reusable sessions so the founder reviews dozens of items, not hundreds.

**What a summer launch means for football.** If Gate 1 starts in January 2027, the 08 timeline puts TestFlight at weeks 19–22, around June 2027. **ASSUMPTION:** that only holds if the founder's reviews keep pace at 10 h/week.

| When | What | Football calendar |
|---|---|---|
| Jan–Feb 2027 | Gate 1 creator test | Start of the off-season |
| Feb–Apr 2027 | Concierge (≤15 athletes) | Off-season |
| Apr–Jun 2027 | Build + TestFlight | Late off-season |
| Jul 2027 | Launch | Pre-season sharpen; season starts in August |
| Dec 2027–Jul 2028 | **First full off-season sold through the app** | |

Plainly: the 2027 off-season is served by hand (the concierge). The app's first real selling season is the 2027–28 off-season. A summer launch is fine as long as the concierge carries the 2027 revenue and the learning.

## 4. Creators: the 175K lead

**What it is:**
- A former Temple player with **~175K Instagram followers** (per the founder; check the account before any deal).
- That's above the micro tier (10K–100K) and in the **mid-tier (100K–500K)**.

**What mid-tier costs** ([Kolect](https://www.kolect.ai/guides/influencer-rates), 120K+ collaborations, Aug 2025–Oct 2026, read 2026-12-18):
- **Instagram single post:** median **$650** agreed fee.
- **All platforms:** middle half $400–$1,100.
- **Mid-tier asking prices:** median **$1,680**, 2.8× the agreed fee.
- **Caveat:** Kolect's brands skew to tech, home and lifestyle, not sports.

**The math at $14.99/$59.99:**
- A $650 post breaks even at **≈13 paying parents** ($650 ÷ $50.98 year-1 net per payer, an **ASSUMPTION** carried over from [07](07-app-concept.md#influencer-economics-paid-micro-creators)).
- Under Gate 1's ≤$50-per-pre-order rule, it needs **13 pre-orders**.

**Risks:**
- His audience is probably athletes and fans, not parents. The athlete has to ask a parent.
- A big follower count also brings non-US and adult followers who will never buy.

**How to use him:**
1. **Ask for the audience screenshot first:** age split, US share, and average views on his last 12 posts. Kolect says price per 1,000 views is a better gauge than followers. Its Instagram mid-tier median is **$8.91 per 1,000 average views**.
2. **Offer a performance deal, not just a flat fee.** For example, a small fixed fee plus a set amount per founding-family pre-order from his tracked link. It's cheaper if the post flops and aligns his incentive. **ASSUMPTION:** he'd accept; it's common for creators who know the founder.
3. **FTC disclosure still applies** to a friend, an affiliate deal or a free product: any "material connection" must be disclosed ([16 CFR 255.5](https://www.ecfr.gov/current/title-16/section-255.5)).
4. **Count him as one of the ~six Gate 1 creators**, not a replacement for the test. One post can't tell us whether creator traffic works in general.

## 5. iOS and Android: how hard is it?

**Short answer.** Build the athlete app for **iPhone only** at MVP. Make the **parent side a web page** that works on any phone, Android included. Decide on an Android app later, using data from Gate 1.

### Why iPhone-first is defensible

- **87% of US teens** own an iPhone ([Piper Sandler Taking Stock With Teens, Fall 2025](https://www.pipersandler.com/teens), survey of 10,969 teens). The athlete is the daily user.
- The parent is the buyer, and **parents' phone mix is unknown here** (**ASSUMPTION:** more parents than teens use Android).
- That's why the parent side should not require the app.

### How each piece works

| Piece | iPhone | Android parent | Source |
|---|---|---|---|
| **Athlete app** | Native SwiftUI app | Not needed: the athlete is on iPhone ~87% of the time | Piper Sandler, above |
| **Parent view (weekly recap, plan)** | Web link (also works on iPhone) | **Same web link** | Our design; no store rules involved |
| **Parent pays, in the app** | In-app purchase. If the teen has a child Apple Account in Family Sharing, **Ask to Buy** sends the request to the parent. "Depending on the child's state, country, or region, Ask to Buy is turned on by default and can't be turned off if the child is under 18" | n/a | [Apple Support](https://support.apple.com/en-us/105055), read 2026-12-18 |
| **Parent pays, on the web** | **Allowed in the US.** Apple's Guideline 3.1.1(a): entitlements "are not required for developers to include buttons, external links, or other calls to action in their United States storefront apps" | **Same web checkout** | [App Review Guidelines](https://developer.apple.com/app-store/review/guidelines/), read 2026-12-18 |
| **Web purchase unlocks the iPhone app** | Allowed under 3.1.3(b), "provided those items are also available as in-app purchases within the app." So keep in-app purchase in the app as well | | Same page |

**Fees on web checkout:**
- In-app purchase costs 15% (Apple's Small Business Program, already in 07).
- US link-out purchases currently carry **no Apple commission**, because a court injunction blocks one. But Apple has asked the court to approve a fee, proposed at 5% for Small Business Program apps. The Supreme Court argument in *Apple v. Epic* (No. 25-1311) is set for **January 11, 2027** ([AppSubmit](https://appsubmit.io/blog/us-external-purchase-links-october-2026), updated 2026-12-07; [Railbed](https://railbed.com/insights/can-a-mobile-app-sell-through-a-web-checkout-instead-of-in-app-payments), 2026-11-23; both secondary).
- **Treat 0% as today's state, not a permanent one.** The card processor's fee also applies (**ASSUMPTION:** check Stripe's pricing page).
- Gate 1 already uses web checkout for the pre-order, so this path gets tested early.

### If an Android athlete app is added later

| Item | Fact | Source |
|---|---|---|
| Developer account | **US$25 one time** (Apple: $99/yr) | [Play Console Help](https://support.google.com/googleplay/android-developer/answer/6112435?hl=en) |
| Subscription fee (US) | **10% service fee + 5% billing fee = 15%** with Google Play Billing, since 2026-06-30 | [Play Console Help: service fees](https://support.google.com/googleplay/android-developer/answer/112622?hl=en-EN) |
| Parent approval | Family Link "Require approval for" covers paid apps, in-app purchases and prepaid subscriptions. Per a secondary source, requests "do not include … non-prepaid subscription purchases" | [KBY](https://www.kbytechnologies.com/family-tech/require-approval-for-google-play-purchases-and-downloads), checked 2026-12-17; not verified on Google's page |
| Teen audience | Declare target age groups. Google: if an app "targets any users who are under the age of 21, you must consider if they would be considered children under their local laws." The 16–17 group "may be considered to include children in some locales." Under-13 targeting triggers the Families policy (we're 13+) | [Play Console Help: target audience](https://support.google.com/googleplay/android-developer/answer/9867159?hl=en) |
| New personal accounts | Must run a closed test with **12 testers for 14 days** before production. Google's pages describe that rule only for personal accounts. An **organization** account (under the LLC) needs a free D-U-N-S number, which can take up to 30 days | Secondary: [AppInstitute](https://appinstitute.com/google-play-developer-account), 2026-12-06; [Going Stellar](https://goingstellar.ro/research/google-play-developer-account-2026-personal-vs-organization), verified 2026-12-05 |

**How hard it is:**
- **Store compliance is mostly the same work twice:** a privacy policy, the data form (Apple's privacy label, Google's Data safety form), the age declaration, no ad SDKs, and the same claims rules.
- **The real cost is code.** Native SwiftUI means a second app later, in Kotlin or a rewrite. A cross-platform framework (Flutter or React Native) gives both from one codebase. But it makes StoreKit and Ask to Buy, widgets and the Claude Code plan in 08 harder.
- **ASSUMPTION:** an Android version later adds roughly 40–70% of the original build effort. That's a judgment, not a measurement.
- **ASSUMPTION (legal):** state app-store age-verification laws for minors (for example, Texas and Utah) were changing in 2025–26; include them in the lawyer review for both stores.

**How to decide with data:**
1. The Gate 1 landing page logs each visitor's **device OS**, counted without personal data.
2. If **more than 20%** of pre-orders come from families where the *athlete* uses Android (ask one question at checkout), choose a cross-platform framework before the build starts. **ASSUMPTION** threshold.
3. Otherwise build SwiftUI, with the parent side on the web.

## 6. Scope: sport first, football focus, three position groups

The new onboarding:

1. **Sport.** Every sport is listed, so every athlete can sign up.
2. **Position**, for football.
3. **Position group:**
   - **Skill:** WR, RB, CB, S, **K/P**.
   - **Big Skill:** TE, LB, FB, **QB, DE**.
   - **Lineman:** OL, DL.
   - QB, DE and K/P were placed by the founder (2026-12-18); the rest is the draft he didn't change. **ASSUMPTION:** K/P need kicking-specific work no group plan covers; their Skill plan is general speed and strength, and the app should say so.
4. Then the season date, days per week and equipment, as before.

**What non-football athletes get at MVP.** **ASSUMPTION:**
- The free Foundations plan, plus a **general athletic plan** counted back from their season date.
- It is **not** sport-specific, and the app and the ads must not say it is until sport templates exist.
- **Honest risk:** a generic plan for other sports competes head-on with Volt's sport-specific plans, at a disadvantage. The football focus is the product; other sports widen the funnel and show which sport to add next. Count sign-ups by sport.

**Template count, and why the engine must be built from blocks:**

| Track | Groups | Equipment levels | Days/week options | Plan variants |
|---|---|---|---|---|
| Football | 3 (Skill, Big Skill, Lineman) | 3 | 4 (2–5) | 36 |
| General athlete | 1 | 3 | 4 | 12 |
| **Total** | | | | **48** |

**Why blocks:**
- Each variant has about 5 phases (4 off-season + in-season), so writing every plan as a separate document means **~240** templates to sign off. At 10 h/week that's not realistic.
- **Change to 08:** the founder writes and signs off **sessions and progression rules** per group and phase. The engine assembles them by days and equipment.
- The validator (V1–V10) then checks **every one of the 48 variants across a range of season dates** automatically, in CI.
- The founder approves the building blocks; the code proves every combination follows the rules.
- **ASSUMPTION:** that cuts sign-off to dozens of sessions instead of hundreds of plans.

**Exercise list.** The same 78-move draft ([08a](08a-exercise-coverage.md)) serves all three groups; the groups differ in emphasis, load and speed and agility volume. Linemen add more short-area drills (for example, a get-off start and mirror drill); these are founder choices, not added to the list yet.

## 7. Filming the 17 gap drills himself

This replaces "commission about 10 clips" in [08](08-ai-build-plan.md#exercise-demos-licensed-library-founder-films-the-gaps).

**Gains:**
- Cost drops from up to $449 (MoveLoops 10-pack) to **$0 cash**.
- The clips become a credibility asset: the actual coach behind the plan, demonstrating.

**Rules:**
- **Who's on camera:** the founder or another consenting adult, **never minors**. **ASSUMPTION (legal):** filming minors brings parental release and privacy issues.
- **Setup:** one consistent setup (same spot, side and front angles, 5–10-second loops). No music, logos or Temple marks.
- **Review:** a **second qualified coach** checks every clip before it ships (the founder's fiancée, the certified reviewer from section 1). AI may trim, stabilize, color-match and remove backgrounds, but **never change the movement**.
- **Labeling:** clips are labeled "Coach drill." Real video sits next to 3D animation, and the difference in style is visible. Accept it, and make it a feature.
- **Time:** about 2 half-days to film and an evening to review. **ASSUMPTION**, but it competes for the same 10 h/week.

## Open decisions for the founder

1. ~~Price~~ **Decided 2026-12-18: $14.99/mo + $59.99/yr.** All docs updated.
2. ~~If Gate 1 fails~~ **Decided 2026-12-18: revisit after the result.** No commitment to A now; it stays the documented option.
3. ~~CSCS or co-signer~~ **Decided 2026-12-18:** no certification for the founder; his fiancée (certified personal trainer) reviews and co-signs.
4. ~~Position mapping~~ **Decided 2026-12-18:** QB and DE → Big Skill; K/P → Skill.
5. **Insurance** (section 2): not legally required; the founder will decide later (2026-12-18). Recommended before the concierge pilot. Without it, Gate 1 gives away no workouts.
6. **Reviewer credential** (section 1): pending. The founder can't access the certificate yet (2026-12-18). Before her name appears on any page, record the certifying body, whether it is NCCA-accredited, and the expiry date.
7. ~~Heat cutoff~~ **Decided 2026-12-18:** no temperature cutoff; a heat and water reminder on every outdoor session (S6 in `08-ai-build-plan.md`, wording adapted from the CDC).
