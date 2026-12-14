---
name: start-or-sit
description: Compares 2 to 4 specific fantasy football players for a single starting position or FLEX slot (QB, RB, WR, TE, FLEX, Superflex, K, or D/ST) and delivers a decisive start/sit call with evidence and flip conditions. Use when the user asks who to start or sit between specific named players for one lineup spot this week. Do not use when the user wants their entire weekly roster lineup set across all positions (use choose-lineup instead), or asks for rest-of-season rankings, trades, or draft advice.
compatibility: Requires web search to verify current-week NFL matchups, kickoff windows, Vegas lines, weather, practice reports, injury statuses, and recent usage.
metadata:
  version: "1.0"
  phase: "in-season"
  scope: "single-slot"
---

# Start or Sit (Single Position Decision)

## Purpose
Deliver a clear, metrics-driven start/sit verdict between 2–4 specific candidates competing for one weekly lineup slot, tailored to the user's scoring format, position requirements, and floor-vs-ceiling needs.

## Required Inputs
Extract from the user's message or thread context:
- **Candidates:** The 2–4 specific players (or D/STs) being compared.
- **Target slot:** Position (`QB`, `RB`, `WR`, `TE`, `FLEX`, `Superflex`, `K`, `D/ST`) and how many to start (default: start 1, sit the rest).
- **Scoring format:** PPR, Half-PPR, Standard, 4-pt vs. 6-pt passing TD, TE Premium.
- **Target NFL week:** Infer current NFL week when omitted and verify via live search.
- **Optional risk profile:** Balanced (default), Safe Floor (projected favorite / protecting a lead), or High Ceiling (projected underdog / chasing points).

**If inputs are missing:**
- Do not stall over minor omissions. If scoring format or posture is unstated, default to `Half-PPR`, `4-pt passing TD`, `Balanced` posture, state the assumption clearly in one line, and note if a different scoring format (e.g., Full PPR vs. Standard) would flip the call.
- Ask a brief clarifying question *only* if candidate names are ambiguous or the target slot/number of starters is unclear.

## Workflow

### 1. Verify Live Week Context (Mandatory)
Use web search to verify current-week data for every candidate before evaluating. Never fabricate or assume:
- **Availability & kickoff timing:** Opponent, bye status, kickoff window (Thu / Int'l / Sat / Sun Early / Sun Late / SNF / MNF), official injury status (`Out`, `Doubtful`, `Questionable`, healthy), and Wed–Fri practice logs (`DNP`, `LP`, `FP`).
- **Vegas environment:** Game over/under, point spread, and each team's implied point total.
- **Weather:** Stadium roof (dome vs. outdoor) and forecast wind/precipitation (sustained wind >= 15–20 mph or heavy rain/snow materially degrades deep passing and kicking).
- **Recent usage (last 2–4 weeks):** Snap share, route participation, target share, carries/opportunity share, red-zone usage, and any recent depth-chart, coaching, or QB changes.

If browsing is unavailable or live details cannot be verified, state that explicitly and focus on structural role + pre-kickoff items the user must confirm.

### 2. Evaluate Using Position-Specific Metrics
Score the candidates on the metrics that actually drive weekly fantasy points for the target slot:

- **QB:**
  - Rushing equity (designed runs, scrambles, red-zone carries) — huge weekly floor & ceiling driver.
  - Vegas implied team total & projected pass volume (attempts, dropbacks).
  - Efficiency (`EPA/play`, `CPOE`) and scoring sensitivity (6-pt passing TD narrows the gap between pocket passers and rushers vs. 4-pt).
  - Matchup: Opponent schedule-adjusted FPTS allowed (`aFPA`) vs. QB, opposing pass-rush win rate vs. offensive line pass protection, coverage fit, and wind/weather.
- **RB:**
  - Volume & role: Snap share, opportunity share (% of team carries + targets), goal-line/red-zone share.
  - Receiving role: Route participation & target share (heavily amplified in Full/Half PPR; protects floor in negative game scripts).
  - Game script: Favored teams with high implied totals feed rushing volume late; heavy underdogs squeeze two-down grinders while boosting pass-catching backs.
  - Matchup: Opposing run-stop / front-seven strength and targets allowed to RBs.
- **WR:**
  - Sticky volume & efficiency: Target share (>25% = elite floor), Targets Per Route Run (`TPRR`), route participation, Air Yards share / `WOPR`, Yards Per Route Run (`YPRR`).
  - Scoring fit: Full PPR boosts high-target slot/possession WRs; Standard boosts deep-threat/red-zone TD profiles.
  - Matchup: Shadow cornerback risk, slot-vs-perimeter alignment vs. opponent weakness, man-vs-zone coverage tendencies, and wind (>15–20 mph penalizes deep-ball profiles).
- **TE:**
  - Route participation (strongly favor >= 70% of dropbacks; fade part-time blockers).
  - Target share, red-zone target share, and TE Premium bonus multiplier.
  - Matchup: Opponent `aFPA` to TEs, LB/safety coverage vulnerability, and team implied total.
- **FLEX / Superflex (Cross-Position):**
  - Normalize candidates through the active scoring rules: Full PPR elevates high-target WRs and pass-catching RBs; Standard tilts toward red-zone/volume RBs; Superflex strongly favors starting a healthy QB unless a QB has severe benching/floor risk versus an elite skill player.
- **D/ST:**
  - Opposing Vegas implied team total (lowest opponent total is the #1 predictor).
  - Sack/turnover upside: Team pressure rate vs. opposing OL, opposing QB sack/turnover rate, backup QB starts, and bad-weather chaos.
- **K:**
  - High team implied total + dome/clean weather (avoid >= 15 mph winds or harsh outdoor conditions).
  - Offense that drives consistently into field-goal range without automatic 100% TD conversion, plus kicker 50+ yard range/accuracy.

### 3. Run the 5-Factor Decision Matrix
Weigh candidates in order of reliability:
1. **Health & Availability:** Clean `FP` status beats a risky `Questionable` / Friday `DNP` unless the talent/volume gap is massive and a clean late-window pivot exists.
2. **Core Volume & High-Value Touches:** Sticky opportunity (snaps, routes, targets, red-zone touches) beats low-volume efficiency spikes.
3. **Vegas Environment & Game Script:** Higher implied team total and favorable game script break close ties.
4. **Position-Specific Matchup & Weather:** Coverage/front-seven fit and wind/rain disruptors.
5. **Floor vs. Ceiling Fit:** Match the recommendation to the user's posture (or call out explicitly if Floor and Ceiling point to different players).

### 4. Check Kickoff-Window Lock Risk
If one candidate plays earlier (e.g., Thursday Night or Sunday 1:00 PM) and another is `Questionable` in a later window (Sunday Late, SNF, MNF), explicitly address the lock dilemma and give a clear decision rule before the early game kicks off.

## Output Format

1. **Verdict** *(lead immediately with the answer)*:
   - **START:** `<Player(s)>` | **SIT:** `<Player(s)>`
   - **Confidence:** `High` / `Medium` / `Toss-Up` | **Assumptions:** `<Week, Scoring Format, Posture>`
2. **Side-by-Side Comparison** *(Markdown table)*:
   | Player | Matchup & Implied Total | Kickoff | Health / Weather | Key Usage Metric | Profile |
   | :--- | :--- | :--- | :--- | :--- | :--- |
3. **Why This Call Wins**: 3–5 concise, evidence-backed bullets focused strictly on the deciding edges (volume, Vegas/script, matchup, health/weather).
4. **Floor vs. Ceiling & Flip Conditions**:
   - Explicitly state whether the call changes if the user needs **Safe Floor** vs. **Max Ceiling**, or if their league uses a different scoring format (e.g., Full PPR vs. Standard).
   - List concrete pre-kickoff flip triggers (e.g., injury/inactive news, Friday practice log, wind threshold, or kickoff-lock rule).

## Guardrails & Final Checks
- Never recommend an `Out`, `IR`, or bye-week player over an active player.
- **Anti-bias filter:** Reject box-score chasing (fluke TDs on tiny snap counts), name-value inertia (ignoring lost role or backup QB downgrades), and blind matchup chasing (starting a low-usage player solely for an easy opponent over a high-volume starter).
- Verify before replying:
  - [ ] Verdict is stated immediately at the top with a confidence level.
  - [ ] Live week opponents, kickoff windows, Vegas lines, weather, and injury/practice reports were verified (or missing verification explicitly noted).
  - [ ] Position-specific metrics (not generic boilerplate) drove the comparison.
  - [ ] Kickoff-window / GTD lock timing is addressed whenever candidates play in different windows.
  - [ ] Concrete flip conditions (floor/ceiling, scoring, or pre-kickoff news) are provided.
