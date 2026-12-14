---
name: start-or-sit
description: Compares 2 to 4 specific fantasy football candidates for one starting position or FLEX slot (QB, RB, WR, TE, RB/WR/TE FLEX, K, or D/ST) for Let Mike Cook (Weenie Hut Sr.), enforcing live Flaim roster/opponent verification, evidence-before-consensus analysis, injury workload scenarios, substantive counterarguments, and ET lock deadlines. Use when the user asks who to start or sit among specific named players for one lineup spot this week. Do not use for full-roster weekly lineup optimization (use choose-lineup), waiver/streaming plans (use waivers-and-streaming), or reviewing past weeks (use post-week-review).
compatibility: Requires connected league-data tools (Flaim or equivalent MCP server) and current web search.
metadata:
  version: "3.1"
  phase: "in-season"
  scope: "single-slot"
---

# Start or Sit (Single-Slot Decision)

## Mandatory Steps (Do Not Skip)

1. **Pull live roster, opponent, and NFL state first:**
   - Via Flaim: refresh target week, my roster, other likely starters, locked slots/players, opponent's roster/lineup (and obvious optimal upgrades), live scores, standings, and **verified availability** of every candidate. Pull the full league D/ST points+yards table whenever comparing defenses.
   - Explicitly label every candidate's status (`On My Roster`, `Free Agent`, `On Waivers`, `Owned by <Team>`, or `Hypothetical / Unverified`). Never treat a hypothetical add as startable; if an add is being weighed, name the exact drop candidate and roster cost.
   - Via web search: verify each candidate's opponent, bye, **ET** kickoff time, official injury tag, Wed–Fri practice logs (`DNP`/`LP`/`FP`), Vegas game total/spread/implied team total, stadium weather (flag sustained wind >= 15–20 mph or heavy precipitation), and last 3–5 game usage vs. season baseline. Timestamp breaking news and disclose any missing metric—never invent stats.

2. **Build an independent read before consulting projections or consensus:**
   - Compare candidates on actual opportunity quality, structural role trends (separating repeatable volume from fluke TDs/garbage time/one-game scripts), QB/OL/offense quality, matchup fit, and our exact league scoring levers (Full PPR targets, 4-pt pass TD rushing floor, distance FG `3/4/5/6`, points+yards D/ST).
   - For any injured, returning, or recently exited candidate (or key teammate/QB affecting them), explicitly test **(a) normal workload, (b) active/limited or decoy risk, and (c) out / early exit**—and note whether external projections still assume a normal workload.
   - Never recommend an `Out`, `IR`, or bye player over an active starter, and never decide on reputation or draft capital alone.

3. **Cross-check independent analysts and steelman the loser:**
   - Pull at least two genuinely independent analysts/outlets (e.g., FantasyPros, Fantasy Life, ETR, RotoWire, PFF, FTN). Read the substantive *why*, check publication dates to discard stale takes, avoid double-counting consensus aggregators with their own contributors, and investigate disagreements with your independent read rather than averaging them.
   - Construct the **strongest concrete, non-fluke case** for why the rejected candidate could outperform your pick (role, script, efficiency, or health path—not weak filler).

4. **Anchor the verdict in matchup posture and lock timing:**
   - Place the decision inside my full roster, opponent's current/optimized lineup, cross-team correlations, and playoff/total-points tiebreaker stakes. Justify any floor-vs-ceiling tilt rather than defaulting to clichés.
   - Respect all already-locked slots/players. If the call ripples into RB/WR/TE or `FLEX` slot placement, show the lineup tradeoff and keep later-kickoff starters in `FLEX` whenever feasible.
   - If candidates play in different kickoff windows and a later option is questionable without a credible late pivot, explicitly price that lock risk *before* the earlier candidate kicks off.

## Output Requirements (Decision-First, No Filler)
Lead immediately with a decisive call (even when close) and scale depth to closeness, injury risk, and stakes:
- **Verdict & Confidence:** Bold `START` / `SIT` call, target slot, candidate availability status, confidence (`High` / `Medium` / `Low–Toss-Up`), and the single biggest uncertainty.
- **Evidence Table:** Candidate, availability, opponent & implied total, **ET** kickoff/lock status, health/practice/weather, key 3–5 game usage metrics, ESPN vs. independent projections, and floor/ceiling profile.
- **Independent Read vs. Consensus:** Concrete usage/trend/injury-scenario reasoning and how it reconciles with dated external analysis.
- **Strongest Counterargument & Matchup Fit:** Specific path by which the sit candidate wins, plus how my opponent, correlations, or FLEX timing affect the call (distinguishing projection disagreement from player variance—no fake probabilities).
- **Flip Triggers & ET Deadline:** Exact pre-kickoff triggers that flip the call (`If X -> Flip to Y`), earliest lock and latest safe check-in in **ET**, and timestamped key sources + open gaps.
