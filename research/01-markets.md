# Phase 1 — Hot Consumer Markets

_Research date: 2026-12-18. Sources are from the last 12–18 months unless noted. Anything I could not verify is marked **ASSUMPTION**._

## How I measured "hot"

Third-party "market size" reports (openPR, Market.us and similar) disagree wildly. One puts meditation apps at a 48.9% CAGR and another at 12.2%, so I **did not use them for ranking**. I ranked on four signals I could check:

1. **Live App Store money.** The US top-grossing charts by category, pulled 2026-12-18 from Apple's RSS feed (via Firecrawl Alexandria `apps-apple-com/apps/top_charts`). Snapshot saved in research notes.
2. **Sensor Tower weekly US revenue** for the top apps (Q3/Q4 2025 blog posts).
3. **RevenueCat State of Subscription Apps 2026** (115k apps, $16B revenue, 2025 data). Source: https://www.revenuecat.com/state-of-subscription-apps
4. **Demand shocks:** funding, M&A and population changes such as GLP-1 adoption.

### The benchmark that frames everything (RevenueCat 2026)
- **Health & Fitness is the #1 category on almost every money metric.** Median revenue per install (RPI) is $0.48 at D14 and $0.66 at D60, against $0.23 and $0.34 for all apps. Median month-1 realized LTV (RLTV) is $24.23 and yearly RLTV is $35.64, both the highest of any category. Trial-to-paid and download-to-paid conversion lead too (alongside Travel).
- H&F users buy **annual** plans (68% of plans; 59% of revenue). Annual plans renew far better than weekly or monthly (83.4% overall vs 39.2% monthly).
- **Warnings:** 14,700+ new subscription apps launch per month, up from ~2,000 in 2022. Apps launched before 2020 still earn 69% of revenue. AI apps earn 41% more per payer but churn 30% faster. Hard paywalls convert 5× better than freemium (10.7% vs 2.1%), and year-1 retention is about the same for both.
- North America median yearly price: **$39.99**; monthly **$9.99**.

---

## Market scan (10 markets)

### 1. Strength training & workout programming
- **Growth signals:** #1 top-grossing US Health & Fitness app on 2026-12-18 is **LADDER Strength Training Plans**. MacroFactor (#11), Fitbod (#18), Runna (#21), Hevy (#28), Liftoff (#33), STNDRD (#37) and Gymverse (#38) are also in the top 40, so **8 of the top 40 are coached or programmed training apps**. ACSM's trend surveys keep wearables at #1, with apps and strength training in the top five (https://ayurphysio.com/blog/acsm-fitness-trends-2027, secondary summary).
- **Subscription proof:** LADDER, Fitbod, Hevy Pro and Runna are all subscription-only for full use. H&F annual-plan share is 68% (RevenueCat).
- **Top 3 apps / revenue:** LADDER: no public revenue (**ASSUMPTION:** high 8 figures, since it holds the #1 rank). Strava: ~$1.3–1.5M/week US (Sensor Tower Q3/Q4 2025), about **$70M/yr US** annualized (**ASSUMPTION:** flat weeks). Peloton app: no app-only number I could verify.
- **Verdict:** Hot and growing, and the user's background fits it. The middle is crowded, so the gap has to be a specific user.

### 2. Nutrition & weight management (including GLP-1)
- **Growth signals:** **12% of US adults say they're currently taking a GLP-1** (KFF poll, Oct 27–Nov 2 2025). That's up from 6% in May 2024, and **18% have ever taken one** (https://www.kff.org/public-opinion/poll-1-in-8-adults-say-they-are-currently-taking-a-glp-1-drug-for-weight-loss-diabetes-or-another-condition-even-as-half-say-the-drugs-are-difficult-to-afford/). **MyFitnessPal acquired Cal AI** (announced 2026-03-02, https://www.beneschlaw.com/news/benesch-advises-myfitnesspal-on-acquisition-of-cal-ai-the-viral-calorie-app/). Cal AI was reported at "$30M+ revenue" (TechCrunch via Facebook post, https://www.facebook.com/techcrunch/posts/1455681839759012/). The deal price is unverified: social posts say $50M and $100M+, so treat it as **ASSUMPTION**.
- **Subscription proof:** 7 calorie and nutrition apps are in the H&F top 40 (MyFitnessPal #2, Cal AI #10, MacroFactor #11, BitePal #12, MyNetDiary #17, Lose It! #19, Cronometer #20), plus WeightWatchers #26.
- **Top 3 apps / revenue:** MyFitnessPal: $2.0–3.2M/week US (Sensor Tower Q3+Q4 2025), about **$120M+/yr US** (**ASSUMPTION:** annualized). Cal AI: "$30M+" reported. Photo-calorie tracker startups: typical revenue ~$454K/yr across 21 tracked apps (https://trends.vc/opportunities/photo-calorie-trackers).
- **Verdict:** The biggest demand shock in consumer health (GLP-1). Photo-tracking is now a commodity with an incumbent owner, so the opening is around GLP-1 itself, not calorie logging.

### 3. Youth & amateur sports (parents, athletes, volunteer coaches)
- **Growth signals:** **GameChanger is #3 top-grossing in US Sports**, behind only the NFL and ESPN. TeamSnap (#25), Hudl Fan (#23) and Meet Mobile: Swim (#11) also chart, so parents pay. Aspen Institute Project Play reported average family spending of **$1,016 on a child's primary sport, up 46% since 2019** (secondary: https://www.linkedin.com/posts/dan-soviero_spending-on-a-childs-primary-sport-is-up-activity-7528805002526588929-h6Ls; primary not fetched).
- **Subscription proof:** GameChanger earned **$1.7M/week → ~$700K/week US** in Q4 2025, falling as the season ended, with 3.2M → 1.7M active users (https://sensortower.com/blog/2025-q4-unified-top-5-sports-apps-revenue-us-600b7254241bc16eb82da8e8). That's real money, but **very seasonal**.
- **Top 3 apps:** GameChanger (above), TeamSnap (no public figure), Hudl (mostly B2B to schools).
- **Verdict:** Proven willingness to pay, and the strongest founder-market fit (football coach). Risks: seasonality, and many purchases go through teams or clubs rather than individual consumers.

### 4. Women's health (cycle, fertility, menopause)
- **Growth signals:** Flo is #3 H&F top-grossing, at $1.2–1.4M/week US with 10.3M US active users (Sensor Tower Q3/Q4 2025). Natural Cycles (#34) and Clue (#35) chart too, and PCOS Pal (#11 Medical) is new (2024). Midi Health raised a $50M Series C for midlife women's care (https://www.futurefemhealth.com/p/midi-healths-series-c-natural-cycles).
- **Subscription proof:** Strong. Flo is subscription-led.
- **Top apps:** Flo (~**$65–70M/yr US**, **ASSUMPTION:** annualized), Natural Cycles, Clue.
- **Verdict:** Large and paying, but **heavy regulatory exposure**. Natural Cycles is an FDA-cleared contraceptive, and menopause and PCOS pull toward symptom and treatment claims. Weak founder fit.

### 5. Sleep
- **Growth signals:** Hatch Sleep (#7), Sleep Cycle (#25), BetterSleep (#36) and SnoreLab (#3 Medical) all chart, but the category is mature: the top apps launched 2009–2017.
- **Subscription proof:** Yes. Calm is ~$940K/week US (Sensor Tower Q4 2025), though that includes meditation.
- **Verdict:** Paying but saturated. Wearables (Apple, Oura, Whoop) now give sleep scores for free.

### 6. Mental health & meditation
- **Growth signals:** Calm (#6), Headspace (#13), Insight Timer (#15) and Finch (#16, the newest, from 2021) chart. Affirmation apps (#22, #23) also make money.
- **Subscription proof:** Strong historically, but the category is a mature duopoly. The newest winner (Finch) uses game mechanics, not content.
- **Verdict:** Saturated. Clinical features carry FDA and HIPAA risk. **Killed.**

### 7. Personal finance
- **Growth signals:** Rocket Money (#4), Copilot (#5), Monarch (#6), YNAB (#7) and EveryDollar (#10) are all subscription apps in the US Finance top 10. New "settlement claim finder" apps (2025) are charting too.
- **Subscription proof:** Strong. YNAB annual is $109 (https://finance.yahoo.com/news/top-4-apps-automate-finances-170012559.html).
- **Verdict:** Paying users, but you need bank aggregation (Plaid fees), security and trust, and you'd be up against five well-funded incumbents. Weak solo-builder fit. **Killed for this brief.**

### 8. Parenting (infant/toddler)
- **Growth signals:** Huckleberry is **#1 top-grossing in US Medical**. Pregnancy+, Nara Baby and WeMoms chart. Nanit and Owlet (hardware) chart in Lifestyle.
- **Subscription proof:** Yes, but smaller than it looks. Huckleberry peaks at ~$72K/week US (Sensor Tower Q4 2025), about **$3.7M/yr US** (**ASSUMPTION:** annualized).
- **Verdict:** Real but small revenue. Users churn out as the child ages. Pediatric advice is close to medical. Mid-pack.

### 9. Dating
- **Growth signals:** Match Group paying users **fell 5% YoY to 13.5M** while Hinge payers grew 15% to 2M (https://ca.marketscreener.com/news/match-group-beats-revenue-estimates-as-hinge-grows-tinder-resets-amid-ai-push-ce7f58dcd180f620).
- **Verdict:** Network effects make it impossible to cold-start solo. **Killed.**

### 10. Productivity / ADHD
- **Growth signals:** Tiimo won Apple's iPhone App of the Year 2025, priced $42–54/yr (https://www.tiltaken.com/articles/tiimo-vs-structured-2026). The overall Productivity top-grossing chart is dominated by AI giants (ChatGPT, Claude, Gemini, Grok).
- **Verdict:** Productivity is mostly monthly revenue (91%), and AI apps churn 30% faster. You'd compete with free general-purpose AI assistants. **Killed.**

### (Bonus) Pets
- **Verdict:** I found no top-grossing evidence and only weak, report-mill growth claims. Dog-training apps give away 30-day courses for free (Pupford). **Killed.**

---

## Ranking

Scored 1–5 on each signal. Weights: money now 35%, growth/shock 25%, subscription habit 20%, solo-build feasibility 10%, founder fit 10% (tiebreaker only).

| Rank | Market | Money now | Growth / shock | Sub habit | Solo feasibility | Founder fit | Weighted |
|---|---|---|---|---|---|---|---|
| 1 | Nutrition & weight mgmt (GLP-1) | 5 | 5 | 4 | 4 | 4 | **4.65** |
| 2 | Strength training & programming | 5 | 4 | 5 | 4 | 5 | **4.60** |
| 3 | Youth & amateur sports | 3 | 3 | 3 | 4 | 5 | **3.35** |
| 4 | Women's health | 4 | 3 | 4 | 3 | 1 | 3.35 |
| 5 | Sleep | 3 | 2 | 4 | 4 | 2 | 2.95 |
| 6 | Parenting | 2 | 3 | 3 | 4 | 2 | 2.65 |
| 7 | Personal finance | 4 | 3 | 4 | 1 | 1 | 3.15 |
| 8 | Mental health | 3 | 2 | 4 | 3 | 2 | 2.85 |
| 9 | Productivity/ADHD | 3 | 3 | 2 | 3 | 1 | 2.60 |
| 10 | Dating | 3 | 1 | 3 | 1 | 1 | 2.10 |

(Math, using GLP-1 as the example: 5×.35 + 5×.25 + 4×.20 + 4×.10 + 4×.10 = 4.65.)

Personal finance scores 3.15, above some markets ranked ahead of it, but I dropped it to #7 by hand: you'd need Plaid and security infrastructure from day one, which fails the solo-MVP test outright.

Youth sports and women's health tie at 3.35. **Youth sports wins the tiebreaker on founder fit and lower regulatory risk.** That is exactly what the brief says the background should be used for.

## Top 3 markets → Phase 2
1. **Nutrition & weight management, through the GLP-1 lens.** The largest new demand shock in consumer health.
2. **Strength training & programming.** The #1 top-grossing H&F app is a strength-plan app.
3. **Youth & amateur sports.** Proven parent spending, with direct founder fit.

> Note: markets 1 and 2 overlap. GLP-1 users are told to strength train and eat protein to keep muscle. Phase 2 tests that overlap directly.
