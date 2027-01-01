# Player-prop picks: record and rules

## What this is

**This is a competition between AI models.** Each model makes picks under the same rules, and every pick is logged and graded against box scores. The best model will be kept and the others deleted.

This log is one model's entry. It is unrelated to the HS training-app project described in `CLAUDE.md`.

## Rules every pick follows

- Lines and stats come from live sources found that day, never from memory. Every line is shown with its odds and book (the user bets on DraftKings).
- **The model:**
  - Counts (assists, receptions, TDs) use Poisson or negative binomial.
  - Yardage uses gamma.
  - NBA points use a normal distribution.
  - Break-even is the no-vig probability. Pinnacle's no-vig price serves as a sharper cross-check.
- **Edge:** a pick needs an edge of at least 5 points.
- **Sizing:**

  | Edge (points) | Units |
  |---|---|
  | 5–7 | 0.5u |
  | 7–10 | 1u |
  | 10+ | 1.5u |

- At most one pick per player, and no correlated picks.
- "No play" is a valid answer. A forced pick with no edge is the worst outcome. A losing pick with a sound edge is fine.
- Results are recorded as they happened, losses included. Nothing is regraded or hidden.

## Record (through Dec 29, 2026)

| Bet type | Record | Units | Risked | File |
|---|---|---|---|---|
| Straight props, Dec 20 | 9–1 | +6.46u | 8.5u | `picks_2026-12-20.csv` |
| Straight props, Dec 21 | 1–1 | −0.61u | 1.5u | `picks_2026-12-21.csv` |
| Straight props, Dec 22 | 0–1 | −1.00u | 1.0u | `picks_2026-12-22.csv` |
| Straight props, Dec 23 | 1–1 | −0.63u | 1.5u | `picks_2026-12-23.csv` |
| Straight props, Dec 25 | 0–1 | −0.50u | 0.5u | `picks_2026-12-25.csv` (7 other games No play) |
| Straight props, Dec 26 | 0–1 | −0.50u | 0.5u | `picks_2026-12-26.csv` (Davis pick void; 9 games No play) |
| Straight props, Dec 27 | 0–1 | −1.00u | 1.0u | `picks_2026-12-27.csv` (all other NFL and NBA games No play) |
| Straight props, Dec 28 | 0–0 | 0.00u | 0u | `picks_2026-12-28.csv` (no plays) |
| Straight props, Dec 29 | 0–1 | −1.00u | 1.0u | `picks_2026-12-29.csv` |
| **Straight props, total** | **11–8** | **+1.22u** | **15.5u** | |
| 4 p.m. parlay | 1–0 | +2.85u | 0.5u | `parlay_2026-12-20.csv` |
| TD round robin | 0–4 | −1.00u | 1.0u | `roundrobin_2026-12-20.csv` |
| **Net** | | **+3.07u** | **17.0u** | |

**Not counted:**
- **SNF alt parlay (`parlay_snf_2026-12-20.csv`):** informational only. It would have won.
- **Alt-line parlay v2:** the user asked that it be left out.
- **Dec 24, Texans at Eagles (TNF):** No play. No prop cleared a 5-point edge (`picks_2026-12-24.csv`).

**Pending:** none. Dec 30, Dec 31 and Jan 1: no plays (`picks_2026-12-30.csv`, `picks_2026-12-31.csv`, `picks_2027-01-01.csv`).

## Lessons from losses

- **Dec 21, DeVito U158.5 (255 yds):** I leaned on low projections and discounted FFT's 213. Next time, a projection range that wide means smaller stakes or no bet.
- **Dec 22, Podziemski U4.5 ast (11 ast):** I bet against a one-point line move based on with/without-Curry splits. But those splits came from games where Green and Melton played. With Curry, Green, Melton and Horford all out, the market read the role change correctly. Don't fade a big injury-driven line move unless the splits match tonight's lineup.
- **Dec 23, Coby White O19.5 pts (7 pts in 13 min):** He left with a left groin injury after a collision on a screen and didn't return. This is mostly variance, not a model miss, but he was 1-for-6 before he left, so it isn't evidence the read was right either. A points over depends on a full 30+ minutes, so the risk of leaving early is part of the bet. No change to the method; keep sizing points overs at 1u at most unless the edge holds up across both books.
- **Dec 25, Mikal Bridges O12.5 pts (0 pts, 0-for-9 in 38 min):** The minutes held up (38), so the role read was right; the miss was the shot-making, against the league's best team in a 93-91 game. But two warnings were there: the line moved down from 13.5 to 12.5 with no news, and I picked against the Spurs' defense. When the market moves against a stat-based edge without news, and the opponent is an elite defense, treat that as a reason to pass rather than to shrink the stake.
- **Dec 26, Deni Avdija O7.5 reb (6 reb in 34 min):** I added +0.3 to his projection because the *opponent* lost Davis, George and Ayton. The extra rebounds went to Portland's centers (Clingan 14, Robert Williams 10), not to Avdija. When a big man is missing on the other team, the opponent's centers gain the most. Give a wing a smaller bump, or none.
- **Dec 27, Bryce Young O235.5 pass yds (172 yds):** the market sat 40 yards below his 276 average, and I explained the gap away as the market being slow on his breakout. It wasn't: an elite defense plus a 42.5 total meant a low-scoring game, and once Carolina led it ran 39 times. When a line sits far below a player's average against a top-5 defense in a low-total game, believe the market. Same lesson as passing on Cousins on Dec 26, and I should have applied it here.
- **Dec 29, Desmond Bane O19.5 pts (3 pts):** 1-10 shooting, early foul trouble and a 23-point blowout. The process held up: an 8-game split with the role already set, a projection shaded below that split, Pinnacle on the same side, sized at the 1u points cap. I take this as variance, not a reason to change the method. One check to add: a thin roster on the first night of 3 games in 4 nights (Orlando Magic Daily) can get blown out, and a blowout cuts a scorer's minutes. Look at the schedule and spread before backing a points over.
