---
name: choose-lineup
description: Optimizes a fantasy football manager's complete weekly starting lineup across all roster slots (QB, RB, WR, TE, FLEX, Superflex, K, D/ST), applying schedule/FLEX slot rules, injury/bye triage, matchup floor-vs-ceiling posture, and late-swap contingencies. Use when the user shares their roster and asks to set, pick, review, or optimize their full lineup for the week. Do not use when the user is only comparing 2 to 4 specific candidates for a single position slot (use start-or-sit instead), or asking for trades, drafts, or general waiver rankings.
compatibility: Requires web search to verify current-week NFL matchups, kickoff times, Vegas lines, weather, practice reports, and injury statuses.
metadata:
  version: "1.0"
  phase: "in-season"
  scope: "full-roster"
---

# Choose Weekly Lineup

## Purpose
Build the highest-EV full weekly starting lineup from a user's complete roster, accounting for scoring rules, live injury/bye/weather realities, matchup posture (floor vs. ceiling), correlation, and kickoff-window slot management.

## Required Inputs
Collect from the user's message, uploaded screenshot/roster list, or established thread context:
- **Full roster** (starters, bench, and IR) and **starting slot configuration** (e.g., 1 QB, 2 RB, 2 WR, 1 TE, 1 FLEX, K, D/ST; note Superflex or extra FLEX slots).
- **Scoring format** (PPR, Half-PPR, Standard, 4-pt vs. 6-pt passing TD, TE Premium).
- **Target NFL week** (infer current NFL week when omitted and verify via live search).
- **Optional matchup context:** Projected favorite vs. underdog status, opponent's key players, or live score if mid-week/Sunday late-swap.

**If inputs are missing:**
- If the roster itself is missing, ask for it before generating a lineup.
- If scoring format or slot layout is unstated, assume standard modern defaults (`Half-PPR`, `4-pt passing TD`, `1 QB / 2 RB / 2 WR / 1 TE / 1 FLEX / 1 K / 1 D/ST`), state those assumptions clearly at the top, and proceed—do not stall with unnecessary questions unless the ambiguity would materially break slot legality.

## Workflow

### 1. Audit Roster & Verify Live Week Data
Use web search to verify current-week information before locking any slot. Never guess or rely on stale memory for:
- **Eligibility & bye weeks:** Confirm every player's opponent, kickoff window (Thu / Int'l / Sat / Sun Early / Sun Late / SNF / MNF), and bye status.
- **Health & practice progression:** Check official designations (`Out`, `IR`, `Doubtful`, `Questionable`) and Wed–Fri practice logs (`DNP`, `LP`, `FP`). Treat Friday `FP` as normal expectation; treat Friday `LP`/`DNP` + `Questionable` as elevated game-time risk.
- **Game environments:** Pull Vegas game totals, spreads, and implied team totals (prioritize offenses implied ~24+ points for skill upside; target lowest opposing implied totals for D/ST).
- **Weather:** Flag outdoor games with sustained wind >= 15–20 mph, heavy rain, or snow (primarily downgrades deep passing and kickers).
- **Recent role & usage:** Check recent snap share, route participation, target share/TPRR, carry/opportunity share, and any coaching/depth-chart/QB changes.

If live browsing is unavailable or a specific fact cannot be verified, state that explicitly and label affected slots as needing manual pre-kickoff verification.

### 2. Triage Every Rostered Player Into Tiers
1. **Must-Start Locks:** Clear weekly starters with strong volume and healthy status. Lock them in without wasting output space on lengthy explanations.
2. **Contested Decisions:** Marginal slots (typically WR2/WR3, RB2, FLEX/Superflex, streaming QB/TE/K/D/ST, or injured studs). Evaluate these using position-appropriate metrics:
   - **QB:** Rushing floor (designed runs/scrambles), implied team total, pass volume/efficiency, 4-pt vs. 6-pt pass TD scoring, opposing pass rush vs. OL, schedule-adjusted FPTS allowed (`aFPA`).
   - **RB:** Opportunity share (carries + targets), snap share, goal-line/red-zone role, pass-game route participation (critical in PPR), positive Vegas spread/game script, opposing front-seven run defense.
   - **WR:** Target share, targets per route run (TPRR), route participation, air yards / WOPR, slot-vs-perimeter alignment vs. opponent coverage (man/zone & shadow CB risk), PPR vs. Standard scoring tilt.
   - **TE:** Route participation (favor >= 70% of dropbacks; penalize heavy blockers), target share & red-zone targets, TE Premium bonus, opposing TE `aFPA`.
   - **D/ST:** Lowest opposing implied team total (primary factor), opponent sack/pressure vulnerability, backup/turnover-prone QB, weather chaos.
   - **K:** High team implied total, dome or clean weather, offense that moves the ball reliably with red-zone field-goal opportunities, kicker range/accuracy.
3. **Clear Sits / Byes / Out:** Bench players, bye-week players, and inactive/Out/IR players.
4. **Holes & Streaming Flags:** If any required starting slot has no viable healthy/non-bye option—or has a clearly poor streaming D/ST or K—flag the exact slot and note what to target on waivers (without turning the reply into a full waiver guide).

### 3. Apply Portfolio Strategy (Matchup Posture & Correlation)
Adjust marginal and FLEX calls at the **lineup level**, not in isolation:
- **Projected Favorite (or protecting a live lead):** Minimize variance. Favor high-floor volume (pass-catching RBs, high target-share WRs, clean health reports). Avoid boom-or-bust deep threats or shaky GTDs. When close, starting the QB paired with an opponent's WR1/TE1 can act as a natural lead-protecting hedge.
- **Projected Underdog (or trailing significantly):** Maximize variance and ceiling. Favor high-air-yard/big-play WRs, TD-upside plays, and positive **QB + WR/TE stacks** (or game bring-backs) to generate spike-week outcomes.
- **Neutral / Unknown Opponent:** Maximize expected points with balanced floor/ceiling.
- **Anti-Correlation Check:** Flag close calls that create unnecessary negative correlation (e.g., starting a D/ST against your own starting QB/RB/WR). Do not bench a clear stud solely to avoid conflict, but use it as a tiebreaker on marginal slots.

### 4. Enforce Schedule & FLEX Slot-Placement Rules (Mandatory)
- **The FLEX Rule:** NEVER place a Thursday Night, International/early-window, or Saturday player in a FLEX or Superflex slot. Assign earliest-playing starters to their dedicated positional slots (`RB`, `WR`, `TE`, `QB`) and place the **latest-playing** eligible starter(s) in `FLEX` / `Superflex` to preserve Sunday/Monday pivot flexibility.
- **Game-Time Decision (GTD) Contingencies:** For every `Questionable` starter—especially in Sunday Late, SNF, or MNF games—specify an exact bench pivot that plays in the **same or later** kickoff window. If no same/later-window bench pivot exists, explicitly warn the user before early games lock.

## Output Format

1. **Assumptions & Context** *(1–2 compact lines)*: Week, scoring format, slot layout, and matchup posture (`Balanced` / `Favorite – Floor` / `Underdog – Ceiling`).
2. **Recommended Starting Lineup** *(Markdown table)*:
   | Slot | Starter | Matchup | Kickoff | Status / Risk | Notes |
   | :--- | :--- | :--- | :--- | :--- | :--- |
   *(Respect the FLEX Rule in slot placement; mark locks briefly and flag GTD/weather risks.)*
3. **Key Contested Calls**: Concise, evidence-backed bullets explaining *only* the close decisions (why Starter beat Bench Alternative, citing Vegas/usage/matchup/scoring).
4. **Bench & Inactive Summary**: Quick grouped list (`Bench`, `Bye`, `Out/IR`) with any notable upside stash or contingency role.
5. **Pre-Kickoff Watchlist & Pivot Plan**: Actionable triggers (e.g., Friday practice report, 90-minute inactive check, wind threshold) with exact backup swaps by kickoff window.
6. **Roster / Streaming Flags** *(only if applicable)*: Call out empty slots, bye-week holes, or glaring K/D/ST streaming needs.

## Guardrails & Final Checks
- Never recommend an `Out`, `IR`, or bye-week player as a starter.
- Never place an earlier-kickoff player in FLEX/Superflex when a later-kickoff starter is eligible for that slot.
- Avoid recency/box-score chasing (fluke TDs on low snaps) and name-value inertia (ignoring lost snap share or QB injuries).
- Verify before replying:
  - [ ] Every required roster slot is filled legally (or flagged as an open hole needing an add).
  - [ ] Live week matchups, byes, injuries, and kickoff windows were verified (or gaps explicitly disclosed).
  - [ ] FLEX/Superflex holds the latest-playing eligible starter(s).
  - [ ] Every `Questionable` starter has a concrete contingency plan.
  - [ ] Scoring format and matchup posture are reflected in the close calls.
