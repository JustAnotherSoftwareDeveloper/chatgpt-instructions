---
name: choose-lineup
description: Optimizes the complete 9-slot weekly starting lineup (QB, 2 RB, 2 WR, TE, RB/WR/TE FLEX, K, D/ST) for Let Mike Cook (Weenie Hut Sr.) using live Flaim roster/opponent data, joint RB/WR/FLEX combination testing, injury workload scenarios, late-swap FLEX rules, and ET lock deadlines. Use when the user asks to set, optimize, or review their full weekly lineup. Do not use when comparing 2 to 4 candidates for a single slot (use start-or-sit), evaluating pickups/streamers (use waivers-and-streaming), or auditing past weeks (use post-week-review).
compatibility: Requires connected league-data tools (Flaim or equivalent MCP server) and current web search.
metadata:
  version: "3.1"
  phase: "in-season"
  scope: "full-roster"
---

# Choose Weekly Lineup

## Mandatory Steps (Do Not Skip)

1. **Pull live league & NFL state before forming any take:**
   - Via Flaim: refresh target week, league settings (including the full D/ST points+yards scoring table), my full roster (starters, 7 bench, 1 IR), locked slots/players, opponent's full roster and current lineup, live scores, and standings/playoff tiebreaker context.
   - Via web search: verify every player's opponent, bye, **ET** kickoff time, official injury tag, Wed–Fri practice logs (`DNP`/`LP`/`FP`), Vegas game total/spread/implied team total, stadium weather (flag sustained wind >= 15–20 mph or heavy precipitation), and last 3–5 game usage (snaps, routes, targets, touches). Record timestamps on breaking news; explicitly flag anything that could not be verified.

2. **Audit every rostered player—no reputation free passes:**
   - Check health, snap/route trends, QB/OL situation, and matchup for **every** player on the roster *before* looking at ESPN projections or consensus. Never auto-lock a player on draft pedigree or name value alone (clear, healthy volume starters can be summarized in one line *after* passing the check).
   - For every injured, returning, or mid-game-exit player, explicitly evaluate **(a) normal workload, (b) active/limited or decoy risk, and (c) out / early exit**—and note whether external projections still assume a full workload.

3. **Optimize contested RB/WR/FLEX slots jointly, then validate & attack your call:**
   - Do not pick RB1, RB2, WR1, WR2, and FLEX in isolation. Compare the **top 2–3 legal full combinations** across all unlocked RB/WR/TE candidates under Full-PPR scoring and estimate the realistic edge over my currently set lineup where defensible.
   - Cross-check at least two genuinely independent analysts/outlets (e.g., FantasyPros, Fantasy Life, ETR, RotoWire, PFF, FTN). Read the substantive rationale, discard takes predating injury/depth-chart news, and resolve material disagreements with your independent read rather than averaging them.
   - Pressure-test the recommended lineup with a concrete **blind-name test** and the strongest substantive argument for the runner-up combination. Do not flip merely to look contrarian.

4. **Model the opponent honestly before choosing floor vs. ceiling:**
   - Build **both** the opponent's current lineup AND their **optimal attainable lineup** (respecting their locks, injuries, and bench)—never assume a weak record means a weak weekly lineup.
   - Name the 2–3 players or cross-team correlations most likely to decide the matchup.
   - Only tilt toward floor or ceiling when it measurably improves win probability or total-points playoff seeding—never throw away significant expected points to chase a "boom/bust" narrative.

5. **Enforce locks, FLEX timing, and pre-kickoff contingencies:**
   - Respect every already-locked starter and bench player; never recommend an impossible swap or start an `Out`/`IR`/bye player.
   - **Late-swap FLEX rule:** Put earlier-kickoff starters in dedicated RB/WR/TE slots and the latest-playing eligible starter in `FLEX` whenever feasible (an early FLEX is only acceptable if no eligible later starter exists).
   - For every questionable or weather-exposed starter, name an exact **same-window or later-window** bench pivot (`If X -> Play Y`) and exact **ET** lock/check-in times. If a late questionable starter has **no** credible late pivot, explicitly price that zero-risk *before* earlier alternatives lock.
   - If a slot has a bye/injury hole or clearly weak K/D/ST, flag it briefly with verified league-available options (defer deep add/drop work to `waivers-and-streaming`).

## Output Requirements (Decision-First, No Filler)
Scale depth to closeness, injury risk, and playoff stakes—don't pad obvious locks:
- **Lead with the call:** Exact changes from my current lineup (and estimated gain if defensible) plus a clean 9-slot table (`Slot | Current -> Recommended | Opponent | Kickoff ET | Lock/Health | Key Driver`).
- **Contested decisions & injury scenarios:** Show the runner-up combination, usage/matchup evidence, independent-source reconciliation, injury scenarios, and the strongest case for the alternative.
- **Opponent & matchup reality:** Opponent's current vs. optimized lineup, swing players, and honest uncertainty (separating projection disagreement, player variance, and injury/role risk—zero invented probabilities).
- **Bench, pivots & ET deadlines:** Exact `If X -> Play Y` contingencies, chronological **ET** lock/inactive/weather checkpoints, any glaring streaming flag, and timestamped material sources + open gaps.
