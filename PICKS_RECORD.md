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

## Record (through Dec 22, 2026)

| Bet type | Record | Units | Risked | File |
|---|---|---|---|---|
| Straight props, Dec 20 | 9–1 | +6.46u | 8.5u | `picks_2026-12-20.csv` |
| Straight props, Dec 21 | 1–1 | −0.61u | 1.5u | `picks_2026-12-21.csv` |
| Straight props, Dec 22 | 0–1 | −1.00u | 1.0u | `picks_2026-12-22.csv` |
| **Straight props, total** | **10–3** | **+4.85u** | **11.0u** | |
| 4 p.m. parlay | 1–0 | +2.85u | 0.5u | `parlay_2026-12-20.csv` |
| TD round robin | 0–4 | −1.00u | 1.0u | `roundrobin_2026-12-20.csv` |
| **Net** | | **+6.70u** | **12.5u** | |

**Not counted:**
- **SNF alt parlay (`parlay_snf_2026-12-20.csv`):** informational only. It would have won.
- **Alt-line parlay v2:** the user asked that it be left out.

**Pending:** Dec 23, Coby White points O19.5 (-114, 1u) and Cooper Flagg rebounds O6.5 (-135, 0.5u), in `picks_2026-12-23.csv`.

## Lessons from losses

- **Dec 21, DeVito U158.5 (255 yds):** I leaned on low projections and discounted FFT's 213. Next time, a projection range that wide means smaller stakes or no bet.
- **Dec 22, Podziemski U4.5 ast (11 ast):** I bet against a one-point line move based on with/without-Curry splits. But those splits came from games where Green and Melton played. With Curry, Green, Melton and Horford all out, the market read the role change correctly. Don't fade a big injury-driven line move unless the splits match tonight's lineup.
