# Multi-Criteria Trade-Off Analysis (MCDA)

Load this reference when a decision involves multiple competing objectives that cannot be resolved by hard constraints or dominance alone, or when allocating scarce resources across competing bets.

## 1. Objective Pruning And Consequence Tables

1. **Prune to fundamental objectives:** Trace each stated goal upward ("Why does this matter?") until reaching terminal ends. Evaluate candidates exclusively on fundamental-objective leaves so overlapping means (for example, both "faster build time" and "higher developer velocity") cannot inflate one dimension.
2. **Screen hard constraints first:** Eliminate every candidate that violates a nonnegotiable constraint before comparing trade-offs so strong performance elsewhere never conceals an ineligible option. Record the exact disqualifying constraint.
3. **Build a natural-unit consequence table:** Place surviving alternatives (always including a realistic baseline such as status quo) against 3–7 concise, nonredundant criteria using real units (`$`, hours/month, failure rate, switching weeks, verified capability tier) rather than opaque labels. Represent uncertain cells as explicit ranges rather than fabricated point numbers.
4. **Eliminate dominated options:** Drop any option matched or beaten on every criterion (strictly dominated) and flag practically dominated options whose lone advantage is too minor to justify its sacrifices.

## 2. Qualitative Resolution: Even Swaps

When 2–4 objectives still separate non-dominated finalists, resolve trade-offs directly before introducing numeric weights:

1. Select one objective on which to equalize remaining options (pick an objective with easy-to-judge units such as cost or time).
2. Determine the **even swap**: what concrete adjustment to another objective leaves the decision-maker indifferent to moving an option to the equalized level (for example, adjusting Option A's cost upward by `$X` to compensate for bringing its support tier up to Option B's level).
3. Update the adjusted column and remove the now-equalized objective from comparison.
4. Repeat until one option dominates or a single decisive value trade-off remains; explicitly label any user-owned value swap rather than assuming the exchange rate.

## 3. Eliciting Preferences Without Arbitrary Scores

When user preferences are underspecified, ask 1–2 concrete **range-grounded trade-off questions** instead of asking for abstract 1–10 ratings or importance percentages:

- **Strong prompt:** *"Choosing Option B over Option A costs $3,500 more upfront and requires ~2 weeks of migration, in exchange for eliminating single-vendor lock-in and cutting maintenance by ~4 hours/month. Is avoiding lock-in plus ~48 hours/year worth that upfront cost and migration effort?"*
- **Avoid:** *"On a scale of 1 to 10, how important are cost, lock-in, and maintenance?"*

## 4. Disciplined Quantitative MCDA (Only When Needed)

Introduce explicit numerical weighting only when qualitative consequence tables and Even Swaps cannot settle a complex multi-objective choice and cardinal preference inputs are grounded:

- **Range-sensitive swing weighting:**
  1. List the worst-to-best **observed performance range** across the active surviving options on each criterion.
  2. Picture a hypothetical option sitting at the worst observed level on every criterion.
  3. Identify which single criterion's **swing** from its worst observed level to its best observed level yields the greatest value; assign that swing `100` points.
  4. Score every remaining criterion's *observed* worst-to-best swing relative to `100` (a high-stakes criterion with a tiny observed difference across options rightly receives a low swing weight).
  5. Normalize raw swing points to sum to `1.0` and apply them only to cardinal value scores (never to raw ordinal ranks like 1st/2nd/3rd).
- **Additive independence audit:** Check whether the user's willingness to trade Criterion X for Criterion Y changes sharply depending on Criterion Z (for example, high throughput matters little if reliability drops below an acceptable floor). Where strong interactions exist, model joint profiles or threshold rules instead of a linear weighted sum.
- **Double-counting audit:** Inspect criteria pairs for shared causal mechanisms (for example, scoring both "downtime hours" and "lost revenue from outages") and merge overlapping metrics before weighting.
- **Weight-flip sensitivity check:** Test how far a weight or uncertain consequence estimate must shift to reverse the top two options. If a modest, plausible weight change flips the winner—or the total score gap is narrow—report a conditional tie settled by risk, reversibility, or the user's value call rather than declaring a decisive numeric victory.
- **Decision-aid boundary:** Treat any weighted total as an explanatory aid surfacing trade-offs, never as an automated verdict overriding qualitative nuance.

## 5. Resource Allocation And Portfolio Decisions

When allocating a scarce budget, time, or attention across multiple non-mutually-exclusive bets rather than picking a single winner:

- **Marginal return per binding constraint:** Rank candidate allocations by **incremental value per unit of the tightest constraint** (dollars, hours, headcount, cognitive bandwidth) rather than standalone benefit.
- **Combinations, synergies, and correlation:** Test complementary bundles and barbell splits (for example, funding a reliable core plus a small bounded-loss upside bet) against winner-take-all funding, checking whether funded bets share correlated failure triggers.
- **Minimum effective threshold:** Avoid spreading resources so thinly across projects that several fall below the threshold needed to succeed.
- **Explicit displacement cost:** Name exactly what current commitment, reserve buffer, or competing initiative gets cut, delayed, or thinned to fund each addition.
