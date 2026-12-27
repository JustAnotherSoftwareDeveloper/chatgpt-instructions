# Risk, Expected Utility, And Value Of Information

Load this reference when outcomes involve quantifiable risk, asymmetric payoffs, correlated tail exposures, or a choice between acting now and gathering more information.

## 1. Expected Utility, Risk Capacity, And Tail Asymmetry

- **Risk tolerance vs. risk capacity:** Separate psychological willingness to accept variance (*tolerance*) from objective ability to survive the worst plausible loss without permanent impairment or cascading damage to unrelated core objectives (*capacity*). Reject the highest Expected Monetary Value (EMV) option whenever its plausible downside breaches risk capacity.
- **Nonlinear utility and nonfinancial stakes:** Account for diminishing marginal gains, hard survival or liquidity thresholds, and nonfinancial consequences (health, legal exposure, reputation, autonomy, irreversible time) where EMV distorts real value.
- **Correlated risks and shared triggers:** Check whether seemingly separate risks move together under the same shock (for example, equity compensation, job security, and outside hiring freezing simultaneously during an industry downturn or acquisition). Never multiply correlated failure probabilities as if independent.
- **Payoff skew and hidden erosion:** Distinguish bounded-downside / high-upside bets (where small, recoverable exposure makes a low-probability shot rational) from negative-skew traps (where steady small wins mask catastrophic tail loss) and silent-erosion defaults (where an apparently safe status quo compounds long-term vulnerability).

## 2. Decision Trees, Base Rates, And Break-Even Thresholds

- **Outside-view probability grounding:** Anchor prior probabilities in comparable historical **base rates** and reference classes before adjusting for case-specific evidence; update beliefs using conditional probabilities and Bayes' rule when diagnostic signals arrive.
- **Sequential decision-tree folding:** Order chronological **Decision Nodes** (controllable actions) and **Chance Nodes** (uncertain states), express terminal payoffs in consistent net value or utility units, and fold back right-to-left (expected value across chance branches; best action at decision nodes). Use active calculation tools when multi-branch arithmetic materially improves accuracy.
- **Break-even probability algebra (anti-fake-precision):** When probabilities cannot be pinned tightly, solve for the **break-even probability $p^*$** (or payoff threshold) where two options yield equal expected value (`EV(A) = EV(B)`):
  - If credible evidence places the true probability clearly on one side of $p^*$, recommend accordingly without fabricating precision.
  - If the plausible range straddles $p^*$, evaluate Value of Information or reversible staging instead of guessing.

## 3. Value Of Information (VOI) Protocol

Treat further research, diagnostics, due diligence, or pilots as an economic option competing directly against acting now:

1. **Actionability gate:** Identify the exact uncertainty and confirm that different plausible findings would genuinely change the chosen action. If the preferred option stays identical across all plausible test outcomes, information value is **zero**—stop investigating.
2. **EVPI upper-bound screen (when numeric inputs are defensible):**
   - Compute baseline best expected payoff: `Base EV = max_a E[Payoff(a, State)]`.
   - Flip the tree so nature reveals the true state before choosing: `EVwPI = E[max_a Payoff(a, State)]`.
   - Compute `EVPI = EVwPI - Base EV`.
   - Price **total investigation cost** = direct financial cost + time/effort + cost of delay (forgone upside, expiration risk, carrying cost). If `Total Cost >= EVPI`, reject further investigation immediately.
3. **EVSI for imperfect tests or pilots:** When a test or pilot has material false-positive or false-negative rates, build the sequential tree (`Test vs. No Test -> Test Result -> Optimal Action -> State of Nature`), apply Bayes' rule to update priors conditional on each test outcome, and confirm `Net EVSI = (EV with test - Base EV) - Total Cost > 0` using compatible units and utility assumptions.
4. **Qualitative VOI five-question fallback (when reliable inputs are absent):** Never fabricate formal EVPI/EVSI math from guessed numbers; answer five concrete checks instead:
   - Which specific uncertainty could actually flip the recommendation?
   - What concrete evidence or test would resolve it?
   - How diagnostic is that test (or will it likely return ambiguous noise)?
   - What do obtaining the evidence and delaying action actually cost?
   - Would a small, reversible real-world experiment produce sharper evidence faster than desk research?
