---
name: waivers-and-streaming
description: Evaluates league-verified free agents, waiver pickups, K/D/ST/QB streaming options, and bench or IR stash vs. drop decisions for Let Mike Cook (Weenie Hut Sr.), enforcing live Flaim availability checks, explicit drop-cost pricing, league-specific K/D/ST scoring, and multi-week playoff schedule lookahead. Use when the user asks who to add, drop, stream, or stash on waivers/free agency, or how to manage bench/IR spots near the playoffs. Do not use for setting the weekly lineup from rostered players (use choose-lineup), comparing starters for one slot (use start-or-sit), or auditing past weeks (use post-week-review).
compatibility: Requires connected league-data tools (Flaim or equivalent MCP server) and current web search.
metadata:
  version: "1.1"
  phase: "in-season"
  scope: "waivers-streaming"
---

# Waivers, Streaming, and Bench/IR Management

## Mandatory Steps (Do Not Skip)

1. **Verify real league availability and constraints via Flaim:**
   - Pull my full roster (9 starters, 7 bench, 1 IR), roster/position limits, transaction rules, standings, and **actual available players** in Weenie Hut Sr. Pull the full league D/ST points+yards scoring table whenever evaluating defenses.
   - Tag every target as `Free Agent` or `On Waivers`—never suggest pickups from national ownership % lists, and never assume unverified waiver processing times or keeper costs. If a target is owned by another team, exclude it (or label it explicitly as unavailable).

2. **Price every add against an explicit drop candidate:**
   - Never recommend an add without naming the **exact player to drop** from my roster (or an open bench/IR slot) and proving the net win-probability gain beats keeping the drop.
   - Classify the move's real job: `Immediate Starter Upgrade`, `Multi-Week Playoff Stream`, `Handcuff / Injury Insurance`, `Opponent Block`, or `1-Keeper / Upside Stash`—and clearly separate short-term rentals from keeper value.
   - Do not carry duplicate positions (extra QB, TE, K, or D/ST) by default; justify any duplicate explicitly against the opportunity cost of the dropped skill player.

3. **Apply strict streaming & stash standards (no shallow rankings):**
   - **Kickers:** Never pick solely off team implied total. Check actual FG attempts/game, recent kick volume, distance splits (`<40`/`40–49`/`50–59`/`60+`), accuracy by range, drives reaching FG range, red-zone TD conversion rate, 4th-down aggression, expected competitiveness, and dome/wind under our `3/4/5/6` (`-1` miss) scoring. Diagnose whether a kicker's dip is poor accuracy, weak volume, or variance.
   - **D/ST:** Score candidates against our **exact points-allowed AND yards-allowed** league table (not generic rankings). Weigh opposing implied total, expected yards allowed, pressure/sacks, opponent OL injuries, QB sack/turnover/backup risk, pace, and weather (don't chase fluky return TDs). For playoff streaming, evaluate **multi-week schedules through Week 17**, not just the next game.
   - **Backup / Streaming QBs:** Judge remaining schedule complementarity specifically against my primary QB's tough matchups or bye, respecting 4-pt pass TD and rushing upside.
   - **Injury / IR Stashes:** Explicitly separate **activation/return timeline** from **when the player will command startable snaps and touches**. Near playoffs, ruthlessly cut low-probability or capped-workload stashes when a roster spot buys a high-leverage handcuff, injury fill, or multi-week streamer.

## Output Requirements (Actionable, No Churn)
- **Lead with the ranked move plan:** Table showing `Priority | Add (FA/Waiver Status) | Exact Drop | Purpose | Net Roster Edge`. If no available player beats my current bench, state **No Move Recommended** directly.
- **Evidence & Schedule Lookahead:** Concrete usage, scoring-fit, and multi-week playoff schedule (through Week 17) backing each recommended move, plus the strongest reason *not* to make the drop.
- **Deadlines & Gaps:** Relevant **ET** waiver/lock timing, key pre-claim injury checkpoints, and any unverified waiver rules or missing data disclosed upfront.
