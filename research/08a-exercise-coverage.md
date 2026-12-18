# 08a — Football exercise list vs. animation libraries

_Checked 2026-12-18. The list is a **draft** MVP football list (78 moves) for the founder to edit; it is not yet a program. Companion to [08-ai-build-plan.md](08-ai-build-plan.md)._

**How it was checked.**
- **CrossFitOS:** exercise slugs from its sitemap ([crossfitos.com/sitemap-1.xml](https://crossfitos.com/sitemap-1.xml)). It lists **506** exercise pages, while the site says 624, so a "—" may be a page the sitemap missed.
- **MoveKit:** slugs from its sitemap ([movekit.com/sitemap.xml](https://movekit.com/sitemap.xml)). The fetch was cut off at 262 KB after **495** of the 697 exercises. Four more were confirmed on their own pages: tuck jump, sled push, trap bar deadlift and single-leg RDL. "Not checked" means the move wasn't in the part of the sitemap that loaded and wasn't searched for.
- Matching was by name pattern, then reviewed by hand. "≈ variant" means a close variant is available: for example a dumbbell push press for a barbell push press, or a dumbbell face pull for a band face pull.

| Group | Move | CrossFitOS (free, CC BY-SA) | MoveKit (paid, no credit) |
|---|---|---|---|
| Warm-up | World's greatest stretch | — | — |
| Warm-up | Walking lunge | ✅ | ≈ variant |
| Warm-up | Leg swing | ✅ | ✅ |
| Warm-up | Hip 90/90 switch | — | ✅ |
| Warm-up | Inchworm | ✅ | not checked |
| Warm-up | Lateral shuffle | — | — |
| Warm-up | Carioca | — | — |
| Warm-up | High knees | ✅ | ✅ |
| Warm-up | Butt kicks | — | not checked |
| Speed | A-skip | — | — |
| Speed | B-skip | — | — |
| Speed | Wall drive (acceleration march) | — | not checked |
| Speed | Falling start | — | not checked |
| Speed | Acceleration sprint (10-20 yd) | — | — |
| Speed | Bounding | — | ✅ |
| Speed | Pro agility 5-10-5 | — | not checked |
| Speed | Backpedal | — | not checked |
| Plyo | Box jump | ✅ | ✅ |
| Plyo | Broad jump | ✅ | ✅ |
| Plyo | Squat jump | ✅ | ✅ |
| Plyo | Tuck jump | ✅ | ✅ |
| Plyo | Lateral bound / skater | ✅ | not checked |
| Plyo | Pogo hops | — | ✅ |
| Plyo | Single-leg hop | — | not checked |
| Plyo | Snap-down / depth drop | — | not checked |
| Power | Med ball chest pass | — | not checked |
| Power | Med ball slam | ✅ | not checked |
| Power | Med ball rotational throw | — | not checked |
| Power | Med ball scoop/overhead toss | — | not checked |
| Power | Kettlebell swing | ✅ | ✅ |
| Power | Hang power clean | ✅ | ✅ |
| Power | Power clean | ≈ variant | ✅ |
| Power | Push press | ≈ variant | ≈ variant |
| Power | Trap bar jump | — | not checked |
| Lower | Goblet squat | ✅ | ✅ |
| Lower | Back squat | ≈ variant | ✅ |
| Lower | Front squat | ✅ | ✅ |
| Lower | Trap bar deadlift | — | ✅ |
| Lower | Romanian deadlift | ✅ | ✅ |
| Lower | Bulgarian split squat | ✅ | ✅ |
| Lower | Reverse lunge | ✅ | ✅ |
| Lower | Lateral lunge | ✅ | ✅ |
| Lower | Step-up | ✅ | ✅ |
| Lower | Hip thrust | ✅ | ✅ |
| Lower | Glute bridge | ✅ | ✅ |
| Lower | Single-leg RDL | ✅ | ✅ |
| Lower | Nordic hamstring curl | — | ✅ |
| Lower | Copenhagen plank | — | ✅ |
| Lower | Calf raise | ✅ | ✅ |
| Upper | Push-up | ✅ | ✅ |
| Upper | Bench press | ✅ | ✅ |
| Upper | Dumbbell bench press | ✅ | ✅ |
| Upper | Incline dumbbell press | ✅ | ✅ |
| Upper | Dumbbell shoulder press | ✅ | ✅ |
| Upper | Landmine press | ✅ | ✅ |
| Upper | Pull-up | ✅ | ✅ |
| Upper | Chin-up | ✅ | ✅ |
| Upper | Inverted row | ✅ | ✅ |
| Upper | One-arm dumbbell row | ≈ variant | ✅ |
| Upper | Barbell row | ✅ | ✅ |
| Upper | Face pull | ≈ variant | ✅ |
| Upper | Band pull-apart | ✅ | not checked |
| Upper | Dips | ✅ | ✅ |
| Upper | Farmer carry | ✅ | ✅ |
| Upper | Shrug | ✅ | ✅ |
| Upper | Neck isometrics | ✅ | ≈ variant |
| Core | Front plank | ✅ | ✅ |
| Core | Side plank | ✅ | ✅ |
| Core | Dead bug | ✅ | ✅ |
| Core | Bird dog | ✅ | ✅ |
| Core | Pallof press | — | ✅ |
| Core | Hanging knee raise | ✅ | ✅ |
| Core | Ab wheel rollout | ✅ | not checked |
| Conditioning | Sled push | ✅ | ✅ |
| Conditioning | Jump rope | ✅ | ✅ |
| Conditioning | Bear crawl | ✅ | ✅ |
| Conditioning | Burpee | ✅ | ✅ |
| Conditioning | Mountain climber | ✅ | ✅ |
