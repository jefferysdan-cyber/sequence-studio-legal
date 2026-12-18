# Phase 2b — Niches near the founder's background (Round 2)

_Research date: 2026-12-18._

**Why this round exists.** The founder turned down the Round 1 pick (α, midlife women's strength) because they have no feel for that market. They chose three things for Round 2:
- Founder fit counts as a real criterion at **~25%**.
- Look only at niches **near their background**: sports management grad student, football coach, PT-gym intern, former fitness coach.
- **Everyday consumers pay first**; coaches or trainers paying for themselves are also allowed.

**Method.** Same as Phase 2.
- **Demand:** recent Reddit and forum threads found with Parallel search.
- **Supply:** the iTunes Search API on 2026-12-18 (US store, ratings count as a proxy for installed base), plus App Store pages for in-app purchase price lists.

**How dates are given.** Reddit thread dates are the publish date where the page showed one. Otherwise they are **estimated to the month** from the post ID, interpolated between threads whose dates are known, and marked "≈".

**Sources that failed or weren't used:**
- Firecrawl is out of credits (402).
- Reddit's JSON API timed out through Apify.
- TikTok, Instagram and YouTube were **not covered**: the only route is vidIQ, which costs credits the founder hasn't approved.

---

## Niche 1 — Former HS/college athletes, 22–35, who lost their structure (Round 1 backup "2d")

**Demand: medium–high. The posts are emotional and they recur.**

| Quote | Source | Date |
|---|---|---|
| "after almost four years without consistent training… I don't really have a major goal or upcoming season to prepare for… I've gone from 175 lbs… to 195 lbs" | [r/askfitness — "Advice for a former athlete"](https://www.reddit.com/r/askfitness/comments/1ybu5yz) | ≈2026-12 |
| "Played college volleyball… been out of school since '22 and it is SO HARD… Don't know how to eat, don't know how to exercise without instruction." | [r/WeightLossAdvice — "ex-collegiate athlete really struggling"](https://www.reddit.com/r/WeightLossAdvice/comments/1pox1gh/excollegiate_athlete_really_struggling) | ≈2025-12 |
| "I'm feeling unmotivated and lost without someone next to me pushing me through workouts." | [r/beginnerfitness](https://www.reddit.com/r/beginnerfitness/comments/1wittqq/how_do_i_stay_consistent_working_out_alone) | ≈2026-09 |
| "My partner is a former D1 star athlete who - many years later - is struggling with being 'only' a top recreational player." | [r/sportspsychology](https://www.reddit.com/r/sportspsychology/comments/1t2ydbm/resources_for_former_star_athlete) | 2026-05-03 |
| "To athletes who no longer can be athletes: How did you cope with 'moving on'?" (late 30s) | [r/Advice](https://www.reddit.com/r/Advice/comments/1liufj1/) | 2025-06-23 *(older than 12 months)* |
| "Those who were gym rats, and fell off as life happened… how did you get back on the wagon?" (father of 4) | [r/AskMenOver30](https://www.reddit.com/r/AskMenOver30/comments/1xvqsfv/) | ≈2026-11 |

**Supply: no app is built for this person.** Athlete-style training apps do exist, but they target active athletes or the hybrid trend.

| App | Ratings | Positioning | Price (App Store IAP list, fetched 2026-12-18) |
|---|---|---|---|
| Volt | 16,955 | Sport S&C plans, "2M+ athletes", mostly sold to teams and schools | $19.99/mo, $39.99/3 mo, $129.99/yr; "All plans currently include a free trial" ([App Store](https://apps.apple.com/us/app/volt-strength-training-plans/id1189345596)) |
| Peak Strength | 1,515 | "Athlete Performance Training," sport-specific | Monthly $39.99; Annual $299.00 / $399.99 / $239.99 limited-time ([App Store](https://apps.apple.com/us/app/peak-strength/id1632549195)) |
| Mayhem Athlete | 1,612 | CrossFit-style competitor programs | One reviewer: "$54 up front… then $100-250" per program (review, unverified against the IAP list) |
| HYBRD | 815 (launched 2025-04) | AI coach for hybrid lift + run athletes | Monthly $14.99 / $19.99; Annual $79.99–$119.99; Quarterly $39.99 / $44.99 ([App Store](https://apps.apple.com/us/app/hybrd-get-stronger-faster/id6670271875)) |
| Nonstop | 162 (launched 2026-05) | "Hybrid Athlete Plan," 2 lifts + 2 runs, 8-week blocks | Pro $19.99/mo, $99.99/yr, 7-day free trial ([App Store](https://apps.apple.com/us/app/nonstop-hybrid-athlete-plan/id6764164227)) |
| Garage Gym Athlete | 44 | Home-gym athletic training | not fetched |

Generic giants (FitOn 282K, Fitify 12K, Boostcamp 11.5K) don't speak to "you used to be an athlete."

**Verdict: ✅ shortlist, merged with Niche 2.** The pain is real and it repeats. These posters already know how to train hard; what they lost is **the season, the coach and the reason to show up**. Weaknesses:
- The pain is diffuse. Many of these people need habit and identity help, not programming.
- WTP for this exact framing is unproven. Peak Strength charging $39.99 a month shows *athletes* will pay, but not that *former* athletes will.

## Niche 2 — Adult rec/amateur athletes training for their sport (flag football, men's league, rec basketball, softball)

**Demand: medium. The asks are concrete and goal-dated ("before summer," "men's league this summer").**

| Quote | Source | Date |
|---|---|---|
| "I play flag football… I want to start getting better, faster and quicker. Since we wont play until the summer, does anyone have any program to build Speed, acceleration and Strength" | [r/flagfootball](https://www.reddit.com/r/flagfootball/comments/1q4nid3/flag_football_preseason_workout_plan) | ≈2026-01 |
| "I just recently played my first flag football game and got absolutely worked the whole game, how can i improve my speed and body control?" | [r/gymadvice](https://www.reddit.com/r/gymadvice/comments/1whzp6w/flag_football/) | ≈2026-09 |
| "I felt a pop in my left hamstring… grade 2 hamstring strain… I have a feeling this injury occurred due to me going to hard at practice too quickly." | [r/fitness40plus](https://www.reddit.com/r/fitness40plus/comments/1tg1kqe/) | 2026-05-17 |
| "Former athletes are particularly susceptible to them because their mind still expects them to perform like they did before… I've seen more injuries in slow pitch than I did in three years at a crossfit gym" (commenter) | [r/Softball](https://www.reddit.com/r/Softball/comments/1rpfreh/recommendations_for_getting_in_shape_for_softball/) | ≈2026-03 |
| "I turned 41… looking for a workout routine that's centered around injury prevention and maximizing my potential" | [r/BasketballTips](https://www.reddit.com/r/BasketballTips/comments/1osifs0/) | 2025-11-09 |
| "I'm joining a men's league this summer and am looking to lose some weight and gain some cardio fitness." | [r/bootroom](https://www.reddit.com/r/bootroom/comments/1iwmhxg) | 2025-02-24 *(older than 12 months)* |

**Supply:** the same athletic apps as Niche 1. Volt and Peak Strength do offer sport programs, but they are aimed at competitive or young athletes. Nothing is positioned on **"adult who still plays, wants to be fast and not get hurt."** Speed-specific apps are tiny 2026 entrants: APEX 10 ratings, ThisFiTT 8, JEMP 5, Sprint U 5, AthWay 2.

**Verdict: ✅ shortlist, merged with Niche 1 as "A. Ex-athlete who still plays."** Niches 1 and 2 describe the **same person at two moments**: drifting with no season (1), and signing up for a league to get the season back (2). The league gives them a date, which turns a vague identity pain into a concrete plan with a deadline. The injury theme is a real hook, but **no rehab or injury-diagnosis features** (FDA line). Prevention-oriented warm-ups and load management are fine as general wellness.

## Niche 3 — HS athletes' off-season strength and speed (parent pays) — Round 1's "3b" revisited, consumer side only

**Demand: medium. Parents are lost and already spending money.**

| Quote | Source | Date |
|---|---|---|
| "I feel like I have no direction and have just thrown money here and there and everywhere." (baseball parent) | [r/Homeplate](https://www.reddit.com/r/Homeplate/comments/1wz6s8w/) | ≈2026-10 |
| "My son, who is 13, going on 14 this winter, wants to get stronger… is he too young to have a workout plan during his off-season? If not, what would be recommended and safe" | [r/Homeplate](https://www.reddit.com/r/Homeplate/comments/1w0qu3a/1314_year_old_offseason_workout/) | ≈2026-09 |
| "My 14 year old is starting in the gym, mainly to gain strength for off season and next varsity season. I have always trained for bodybuilding and I don't feel…" | [r/wrestling](https://www.reddit.com/r/wrestling/comments/1s53s0q/wrestling_strengthconditioning_programs) | ≈2026-03 |
| "We've been working with Tread Athletics… remote programming… but like everything else I feel I still need to advocate and drive the process" | [r/Homeplate](https://www.reddit.com/r/Homeplate/comments/1od9r2v/) | 2025-10-22 |
| Freshman summer plan thread; a commenter: "180 athletics has one you can buy. It's good" | [r/Homeplate](https://www.reddit.com/r/Homeplate/comments/1sekdlg/) | 2026-04-07 |

**WTP evidence (parents already pay a lot, mostly offline):**
- Private trainer at $60 a week, about $2,400 a year ([sports360az.com](https://sports360az.com), 2025-10-07).
- Aspen: $1,016 per primary sport (youthathleteperformance.com, 2026-11-17).
- D1 Training franchise programming (thesariders.com).
- Volt team plans $900 / $1,400 per year (B2B).

**Supply:** Volt (16,955) is the consumer-facing leader. Its own App Store reviews describe it as "similar to having a personal trainer, except more affordable." The D1 Training app (89 ratings) is only a booking app for D1 franchise gyms. Tread and 180 Athletics are sport-specific remote programs sold on the web, not as App Store subscriptions.

**Verdict: ✅ shortlist (B).** Strengths:
- Parent WTP is the strongest of any niche in Round 2.
- The founder's football-coach and S&C background makes them credible to parents.

Flags:
- **Users under 13 trigger COPPA.** Restrict the app to 13+ and have the parent own the account.
- **Volt is a real incumbent**, with sport programs and a $129.99/yr consumer price.
- "Safe for a growing kid" claims must stay general wellness: no growth-plate or medical claims.

## Niche 4 — HS/youth football coaches: film, self-scout and opponent tendencies

**Demand: high. Coaches are angry about cost and time.**

| Quote | Source | Date |
|---|---|---|
| "The lowest package is now $1500 for hudl, twice what it was last year." | [r/HighSchoolFB](https://www.reddit.com/r/HighSchoolFB/comments/1ribxqf/) | comment ≈2026-08 ("4mo ago") |
| "We pay about $12,000 a year for Hudl." / "Hudl support is ass, try to go through your sales rep" | [r/HighSchoolFB](https://www.reddit.com/r/HighSchoolFB/comments/1wolkrc/) | ≈2026-09/10 |
| "Unfortunately the budget can't handle HUDL yet." | [Six-Man Football forum](https://sixmanfootball.com/threads/video-analytics-tool.43429) | 2026-10-21 |
| "I am coaching for a team and we have no budget for HUDL. We host all the video on Google drive (I pay for more storage)…" | [r/footballstrategy — "Free Hudl Alternatives"](https://www.reddit.com/r/footballstrategy/comments/1rz7u5g/free_hudl_alternatives) | 2026-03-20 |
| "The biggest market gap is the cost of all these tools. Small high schools led by community coaches don't have the administrative/financial power to pay for all the basics." | [r/footballstrategy](https://www.reddit.com/r/footballstrategy/comments/1jf890v/what_are_the_biggest_gaps_in_football_software) | 2025-03-19 *(older than 12 months)* |

**Price anchors:**
- Hudl HS packages: Silver+ $1,500, Gold+ $2,500, Platinum+ $4,000 per program per year ([hudl.com/pricing/high-school](https://www.hudl.com/pricing/high-school), 2026-03-09).
- Hudl's own estimate: Assist breakdown saves "136 hours/season" ([hudl.com](https://www.hudl.com/resources/assist-by-the-numbers)).

**Supply:**
- Hudl iOS has 16,313 ratings and sits deep inside programs.
- **Hudl itself is shipping AI-powered reports for self-scout** (hudl.com blog, 2026-10-27).
- A 2026 wave of AI scouting entrants: GridironHQ (a coach quoted going from 4–5 hours to 30 minutes), SpiralXO, NXT1 Agent X, iQSports, plus QwikCut and GameStrat as budget alternatives.
- Consumer-style iOS apps for coaches are small: Coach Planner USA Football 31, Football Play Designer 159, Flag Football Playmaker X 274.

**Verdict: ⚠️ shortlist (C), on founder fit alone.** It has the best founder fit in the whole project:
- The founder coaches football.
- They already have self-scout, down-and-distance, formation-motion and alignment-variation tendency-report skills installed in this workspace.

It fails the brief's other tests:
- The buyer is **the program (B2B)**, not an everyday consumer.
- The work happens on **desktop and web next to film**, not iOS.
- The incumbent is adding the exact feature.
- At least 5 funded or AI-native entrants launched in 2026.

It stays in for scoring so the 25% founder-fit weight is tested honestly. **Expect it to lose on Gap, WTP-per-user and iOS fit.**

## Niche 5 — Fitness-test prep with a hard deadline (fire CPAT, police/FBI PFT, military AFT)

**Demand: high intensity, and the stakes are a career.**

| Quote | Source | Date |
|---|---|---|
| "I (22F) have taken the CPAT twice: first time, got to dummy drag and ran out of time; second time, got to ceiling breach and pull and ran out time." | [r/firefighter](https://www.reddit.com/r/firefighter/comments/1stp7qs/failed_cpat_twice_want_to_pass_third_time_on_may) | ≈2026-04 |
| "I took my CPAT today and failed in the maze. I just ran out of energy and could not continue safely." | [r/firefighter](https://www.reddit.com/r/firefighter/comments/1qnrju7/cpat_advice) | ≈2026-01 |
| "I have been steadily preparing for about 4 months now and I feel like I cannot get to a passing point." | [r/1811 — FBI PFT](https://www.reddit.com/r/1811/comments/1wd4p1v/) | ≈2026-09 |
| "I know I'm going to fail my PFT self assessment this weekend 😔… if you fail it, they encourage you to withdraw your application." | [r/FBI](https://www.reddit.com/r/FBI/comments/1vxxqoh/pft_self_assessment/) | ≈2026-09 |
| "I'm seeking advice regarding training prep for the CPAT… most likely won't be until the summer of 2027." | [r/firefighter](https://www.reddit.com/r/firefighter/comments/1yk4emy) | ≈2026-12 |
| "Tips for CPAT after failing by 10 seconds" (later: "I passed it today with a time of 9 minutes 20") | [r/firefighter](https://www.reddit.com/r/firefighter/comments/1ohefkd/) | ≈2025-10 |

**WTP evidence (prices are mostly one-time):**
- MTI one-time plans $39–$99 (e.g., Fire Academy 7-Week); MTI subscription $35/mo.
- FDX $27/mo.
- Domex 12-week plan $119.
- Prepterminal police prep $68.
- Great North $39.
- CPAT test fees $60–$180 per attempt.

These prices come from vendor sites collected during the search pass and are re-verified in 05b if this niche makes the top 3.

**Supply: thin on iOS.**
- CPAT Prep: 0 ratings ($1.99, 2026-04).
- FBI FitTest: 2. Beep Test Police: 11. Police Fitness Trainer: 0.
- Military is the exception: ArmyFit 5,837 ratings, but low-star reviews complain about a forced account, the paywall, lost records and bugs. Army Fitness Calculator has 1,037.

**Verdict: ✅ shortlist (D), with a structural flaw.** The intensity is the highest in Round 2, and iOS supply is nearly empty for fire and police. But:
1. **Use ends at the test.** Pass and you leave, fail and you often quit, so lifetime is 2–6 months. That is why the market sells one-time plans.
2. Each agency has its own test, so content fragments.

Founder fit is moderate: a PT/S&C background is credible, but the founder isn't from fire, police or the military.

## Niche 6 — Solo personal trainers programming and retaining clients

**Demand:** real, but **supply is a red ocean**:
- TrueCoach 36,299 ratings, Trainerfu 3,220, Everfit 2,727, FitSW 1,833.
- Trainerize, as recorded in Round 1.
- Several 2026 entrants with 0 ratings.

The buyer is also a business (prosumer), which ranks below consumers per the founder's answer.

**Verdict: ❌ kill.** It would be a sixth clone in a category with mature, cheap incumbents. Founder fit (PT-gym intern) doesn't overcome that.

---

## Shortlist → Phase 3b

| ID | Niche | Who pays | Founder-fit read (scored in 04b) | Biggest doubt |
|---|---|---|---|---|
| **A** | **Ex-athlete who still plays** (Niches 1+2): 22–40, former HS/college athlete, now in a rec league or wanting a "season" back | The athlete (consumer) | **High.** The founder lived it, coaches athletes, and trained clients | Does "former athlete" convert better than generic fitness? WTP is unproven |
| **B** | **HS off-season athlete plan** (Niche 3): ages 13–18, parent buys | The parent (consumer) | **High.** A football coach and S&C background is credible to parents, and the founder can reach them through teams | Volt incumbent; COPPA/age gating; parents want a human |
| **C** | **Football self-scout/tendencies** (Niche 4) | Usually the program; sometimes the coordinator out of pocket (**ASSUMPTION**, tested in 03b) | **Highest.** The founder already builds these reports | B2B, desktop, Hudl adding AI, crowded with 2026 entrants |
| **D** | **Test-day prep: CPAT / police PFT** (Niche 5) | The candidate (consumer) | **Medium** | Churns at test day; fragmented test standards |

**Killed:** Niche 6 (PT tools).

**Carried forward from Round 1 for re-scoring in 04b:** α (N3-B midlife adaptive strength), β (N2-A, revised gap), δ (N4-A volunteer youth coach).
