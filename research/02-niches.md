# Phase 2 — Underserved Sub-Niches

_Research date: 2026-12-18._

**Method.** I used two kinds of evidence.
- **Demand:** recent Reddit threads that surfaced in searches, as a rough first look. Phase 3 does the full complaint mining.
- **Supply:** App Store competition density. I ran keyword searches against Apple's iTunes Search API on 2026-12-18 and counted each app's ratings. Ratings count stands in for installed base.

A niche is "underserved" when demand is visible and the apps aimed at it are tiny, generic or missing.

Note: Firecrawl credits ran out partway through this phase. App Store data from here on comes through the Apify `web-fetch` actor.

---

## Market 1 — Nutrition & weight management (GLP-1)

| # | Sub-niche (specific user + situation) | Demand signal | Supply (App Store) | Verdict |
|---|---|---|---|---|
| 1a | **GLP-1 users logging shots, doses and side effects** | Very high | **Red ocean.** MeAgain 43,377 ratings (launched 2025-04), Shotsy 36,160, Glowise 6,723, DreamMe 3,828, GlucoPal 3,555, Glapp 1,199, Pep 1,003, plus 15+ smaller trackers launched 2024–2026 | ❌ **Kill.** Commoditized, with 20+ clones. Dosing and side-effect logic also creeps toward FDA "medical device" territory. |
| 1b | **GLP-1 users tapering off or stopping (cost, side effects, plateau) who fear regaining the weight** | High. Many threads: "Anyone stopped tirzepatide and kept the weight off? What worked?" ([r/Biohacking](https://www.reddit.com/r/Biohacking/comments/1x5c0r2/anyone_stopped_tirzepatide_and_kept_the_weight/)); "Stopping" ([r/Zepbound](https://www.reddit.com/r/Zepbound/comments/1t1jpq4/stopping/)); "Restarted, no progress, feeling defeated" ([r/compoundedtirzepatide](https://www.reddit.com/r/compoundedtirzepatide/comments/1tzrenu/restarted_no_progress_feeling_defeated/)). KFF: about half of users say the drugs are hard to afford, which drives people to stop. | No app is positioned on the off-ramp. Tracker apps treat stopping as an edge case (**ASSUMPTION** until the Phase 5 teardown) | ✅ **Shortlist** |
| 1c | **GLP-1 users protecting muscle while losing weight (protein + strength)** | High. "Starting Wegovy and worried about losing my running & lifting routine" ([r/GLP1MedsIndia](https://www.reddit.com/r/GLP1MedsIndia/comments/1t76tcz/starting_wegovy_and_worried_about_losing_my/)); "My experience losing muscle" ([r/GLP1ResearchTalk](https://www.reddit.com/r/GLP1ResearchTalk/comments/1sobq7i/my_experience_losing_muscle/)); "Strength training" ([r/GLP1_loss100plus](https://www.reddit.com/r/GLP1_loss100plus/comments/1lb5xi3/strength_training/)) | **Nearly empty.** GLP-1-specific strength apps: Pep Strength 18 ratings, Strongly 4, Refactor 2, Gym Rookie 2. Generic strength apps (Fitness AI 56,043; Boostcamp 11,487) don't adapt to appetite, nausea or low energy. | ✅ **Shortlist.** This overlaps Market 2. |
| 1d | Busy parents planning family meals around macros | Medium | Crowded (meal planners, Cal AI, MyFitnessPal) | ❌ Kill. No sharp pain found. |

## Market 2 — Strength training & programming

| # | Sub-niche | Demand signal | Supply | Verdict |
|---|---|---|---|---|
| 2a | **Women 40+ in perimenopause or menopause who are starting (or restarting) strength training** | High and emotional. "The fitness industry has completely failed midlife women" ([r/MidlifeRise](https://www.reddit.com/r/MidlifeRise/comments/1vnfqjv/the_fitness_industry_has_completely_failed/)); "Workouts stopped working" ([r/women](https://www.reddit.com/r/women/comments/1ryf1cz/workouts_stopped_working/)); "Fitness app for perimenopause" ([r/perimenopause_under45](https://www.reddit.com/r/perimenopause_under45/comments/1cj4ly1/fitness_app_for_perimenopause/)) | **Mid.** Big women's strength apps exist but aren't midlife-specific (EvolveYou 19,761; Strength by Mari 6,290; Evlo 1,636). The midlife-specific ones are tiny: StrongEra 163, SecondStrength 12, EvolveHer 0. | ✅ **Shortlist** |
| 2b | Beginners with gym anxiety who don't know what to do | High | **Saturated.** LADDER (#1 grossing), Fitbod, Fitness AI, Liftoff, Gymverse | ❌ Kill. You'd go head-to-head with the #1 grossing app. |
| 2c | Garage/home-gym lifters with limited equipment | Medium | Covered by Fitbod/Hevy equipment filters; "Garage Gym Athlete" exists | ❌ Kill. It's a feature, not a niche. |
| 2d | Former HS/college athletes in their late 20s–30s who lost their training structure and identity | Medium (anecdotal) | No dedicated app found | ⚠️ Backup. The pain is real but vague, and WTP is unproven. |

## Market 3 — Youth & amateur sports

| # | Sub-niche | Demand signal | Supply | Verdict |
|---|---|---|---|---|
| 3a | **First-time volunteer youth coaches (football/flag, ages 6–14) who need ready-made practice plans** | Medium. Recurring "fairly new volunteer coach" posts ([r/CoachingYouthSports](https://www.reddit.com/r/CoachingYouthSports/hot/)); builders are already making free tools for this ([r/SideProject](https://www.reddit.com/r/SideProject/comments/1jld3bx/free_tactics_tool_for_youth_coachesfeedback_wanted/)) | **Nearly empty for football.** Coach Planner: USA Football 31 ratings, Coach's Corner 1, Coach Practice Planner 0. MOJO Sports 2,189 (multi-sport). Soccer has Train Effective (13,155). | ✅ **Shortlist.** Strongest founder fit. WTP is the big question. |
| 3b | Parents of HS athletes who want a safe off-season strength program for their kid | Low on Reddit; mostly generic "13-year-old wants to lift" threads | Volt (16,955) and TeamBuildr sell to teams/schools (B2B) | ❌ Kill for now. The buyer is often the school, and consumer demand is thin in the evidence. |
| 3c | Parents recording and streaming games and tracking stats | High | GameChanger owns it (#3 Sports grossing) | ❌ Kill. Incumbent with network effects. |
| 3d | HS athletes chasing college recruiting | Medium | Crowded with paid services (NCSA etc.); NCAA contact rules add complexity | ❌ Kill. Trust- and service-heavy, not an app loop. |

---

## The 4 niches → Phase 3

| Niche | Who, exactly | Why it's promising | Biggest doubt going in |
|---|---|---|---|
| **N1. GLP-1 Muscle Guard** (1c) | Adults on semaglutide or tirzepatide who are losing weight and worried about losing muscle and strength | 12% of US adults are on GLP-1s (KFF, Nov 2025). Every guideline says protein + resistance training. GLP-1-specific strength apps have fewer than 20 ratings each. Fits the founder's training background. | Will they pay for *another* app on top of a costly drug and a tracker app? |
| **N2. GLP-1 Off-Ramp** (1b) | People tapering or stopping a GLP-1 (cost, side effects, insurance, goal reached) who are afraid of regaining | Huge churn pool: 18% have ever used vs 12% currently, so roughly a third of ever-users have already stopped (KFF). Nobody owns "life after the shot". | Fear is high, but is it a *daily* habit? And medical-adjacent wording is a risk. |
| **N3. Midlife Strength (women 40+)** (2a) | Women ~40–60 in peri/menopause who feel their old workouts stopped working | Emotional pain, strong buying power, and the specific apps are tiny | EvolveYou and Strength by Mari could add a "menopause program" quickly. Founder fit is weaker. |
| **N4. Volunteer Youth Coach** (3a) | Parents who said yes to coaching a youth football/flag team and have no practice plans | Founder is a football coach (instant credibility). Football has no real app. | Seasonal (3–4 months a year), and volunteers may not want to pay. |

> N1 and N2 are two phases of one customer journey (on the drug → coming off it). If both score well, they could become one product with two modes. Phase 4 will check that.
