---
name: post-week-review
description: Audits past fantasy football lineup and start/sit decisions for Let Mike Cook (Weenie Hut Sr.), enforcing strict separation between pregame decision quality and outcome variance, verified preserved pregame projections, and anti-hindsight discipline. Use when the user asks to review, grade, or learn from last week's lineup, a past start/sit call, or prior projection misses. Do not use for upcoming lineup optimization (use choose-lineup), active start/sit calls (use start-or-sit), or waiver/streaming moves (use waivers-and-streaming).
compatibility: Requires connected league-data tools (Flaim or equivalent MCP server) and current web search.
metadata:
  version: "1.1"
  phase: "in-season"
  scope: "retrospective"
---

# Post-Week Decision Review

## Mandatory Steps (Do Not Skip)

1. **Pull actual results and isolate strictly pre-kickoff evidence:**
   - Via Flaim: retrieve the target week's actual scores, my started lineup, bench scores, and opponent's actual lineup/score.
   - Reconstruct only what was genuinely available **before kickoff** (official injury reports, Fri/Sat practice logs, inactives, prior usage trends, Vegas lines, weather).
   - **No retrospective projection fraud:** Compare results to pregame projections *only* when those original pregame numbers were explicitly preserved (e.g., earlier in thread or archived). Never label retrospectively fetched or post-game updated ESPN projections as original pregame forecasts—if originals aren't preserved, say so explicitly.

2. **Separate process quality from outcome luck:**
   - Compute: **actual lineup points**, **key alternative lineup points**, and **optimal hindsight lineup points** (respecting eligibility/locks).
   - For every meaningful swing (decisions that changed or threatened the matchup or left material points on the bench), inspect *what actually happened on the field* (snaps, routes, targets, carries, mid-game injuries, game script—not just final box score) and assign each miss to an exact cause:
     - **Good process / unforeseeable variance:** Sound pregame evidence defeated by mid-game injury, fluke TD variance, or freak script.
     - **Foreseeable risk underweighted:** Clear pre-kickoff red flags (injury/workload cap, weather, QB/OL weakness, matchup) were discounted too heavily.
     - **Wrong role or playing-time assumption:** Misread snap/route/target share or missed an emerging structural role shift.
     - **Stale or inaccurate pregame fact:** Relied on outdated news, stale rankings, or unverified status.

3. **Guard against hindsight bias and overreaction:**
   - Never grade a call as "bad" solely because the bench player outscored the starter, or "good" solely because a bad process got bailed out by a fluke TD.
   - Never dismiss an entire projection source based on isolated misses. Recommend a future weighting adjustment **only** when recurring, verified errors support it.

## Output Requirements (Honest, Specific, Zero Hindsight)
- **Headline Grade:** Actual score vs. opponent score, optimal hindsight lineup, points left on the table, and separate grades for **Pregame Process** vs. **Outcome Luck**.
- **Key Swing Autopsy:** Focus only on the 2–4 calls that actually mattered—pre-kickoff evidence vs. on-field usage outcome, preserved pregame projection (when verified), and exact failure/variance bucket.
- **Durable Process Takeaways:** 0–3 concrete, falsifiable adjustments for future weeks—or an explicit confirmation when the process was right and needs no change.
