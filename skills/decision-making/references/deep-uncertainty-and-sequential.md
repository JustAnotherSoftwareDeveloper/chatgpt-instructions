# Deep Uncertainty And Sequential Decisions

Load this reference when probabilities, causal models, or future regimes cannot be estimated reliably (structural or non-stationary uncertainty), or when a single commitment can be broken into staged, adaptive decisions.

## 1. Recognizing Deep Uncertainty

Switch from probabilistic optimization to **Robust Decision Making (RDM)** whenever one or more conditions hold:

- Historical base rates no longer describe future dynamics (**non-stationarity**, such as disruptive technology transitions, regulatory regime shifts, or corporate acquisitions).
- Credible experts or models disagree structurally on causal mechanisms, not merely on parameter ranges.
- Decision-relevant preferences or constraints may themselves shift before the commitment plays out.

## 2. Robust Decision Making And Scenario Discovery

1. **Build a divergent option × future matrix:** Select the 2–3 highest-impact structural uncertainties and construct 3–5 materially distinct, causally coherent plausible futures (avoiding minor ±10% perturbations around one baseline). Evaluate every serious alternative—including status quo—across all futures.
2. **Run scenario discovery (work backward from failure):** For each serious option, explicitly identify its **breaking conditions** (*"Option A fails if X and Y co-occur"*), distinguishing mild underperformance from unacceptable or irreversible loss.
3. **Apply a matched robustness criterion:**
   - **Robust satisficing:** Prefer the option meeting minimum acceptable performance thresholds across the widest set of plausible futures when protecting core objectives dominates.
   - **Minimax regret:** For each future, compute an option's **regret** (`Best option's outcome in that future - This option's outcome in that future`); prefer the option that minimizes maximum regret across futures when both downside protection and avoiding missed upside matter.
4. **Audit the robustness trade-off:** Avoid reflexively optimizing against the worst imaginable catastrophe. State plainly what peak upside a robust choice gives up in favorable futures and verify that the resilience gained justifies that sacrifice.
5. **Favor transferable value:** Give explicit credit to options building **transferable capabilities, portable architectures, or liquid assets** that retain value across multiple futures rather than paying off only in one narrow forecast.

## 3. Reversibility, Real Options, And Adaptive Pathways (DAPP)

Decompose large commitments into sequential choices whenever timing flexibility exists and intermediate evidence will arrive:

- **Reversibility triage:** Classify each piece of the decision as *two-way door* (cheaply reversible), *semi-reversible* (explicit switching or unwinding cost), or *one-way door* (irreversible lock-in and path dependence). Separate what must be decided now from what can wait, and trace which future options each near-term move preserves or forecloses.
- **Real-options and explore-exploit balance:** Under irreversibility, uncertainty, and timing flexibility, committing immediately forfeits the **option value of waiting**, raising the required justification to act now. Balance waiting value and further **exploration** (discovering better options or reducing uncertainty) explicitly against **exploitation** (capturing known returns today) and concrete costs of delay:
  - Expiring offers, windows, or retention packages.
  - Competitive preemption or rising entry costs.
  - Ongoing costs of maintaining flexibility or split attention.
  - Strategic value of credible commitment when hedging weakens execution.
- **Four-part adaptive pathway spec (DAPP):** Whenever recommending a staged or contingent choice, make all four elements concrete:
  1. **Near-term action:** The smallest useful initial commitment, pilot, or hedge to take now.
  2. **Observable signposts:** Specific measurable early-warning indicators to monitor (e.g., retention terms, utilization rates, customer demand, external job-market liquidity—not vague impressions).
  3. **Adaptation Tipping Points / triggers:** Concrete thresholds where the active path ceases to meet objectives or crosses a switching threshold.
  4. **Contingency action with lead time:** The exact escalation, pivot, or exit move—triggered early enough before the tipping point to switch cleanly before lock-in.
