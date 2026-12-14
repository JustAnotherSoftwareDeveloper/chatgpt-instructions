---
name: map-price-tiers
description: Maps live physical-goods price bands, good/better/best tiers, parallel value tracks, marginal-spend step-ups, and diminishing-returns boundaries. Use when the user asks for price tiers, price bands, good/better/best comparisons, comparing multiple budget levels, or "what does spending more actually buy?". Do not use for a single budget ceiling like "best X under $150" (use research-products), brand/retailer analysis (use research-vendors), or single-product checks (use quick-check).
compatibility: Composes with evaluate-evidence, evaluate-pricing-and-sellers, and domain-lenses.
metadata:
  version: "1.0"
  scope: "pricing-tiers"
---

# Map Price Tiers & Marginal Spend

## Mandatory Steps (Do Not Skip)

1. **Scope the market & load supporting skills:** Establish product context, use case, hard constraints, any budget ceiling/target (strict ceilings are hard constraints unless flexibility is signaled), and condition/US-shipping exceptions. Load `evaluate-evidence.md`, `evaluate-pricing-and-sellers.md` (live pricing/availability is always in scope), and the relevant 1–2 archetypes in `domain-lenses.md`.
2. **Scan the live market broadly:** Default to **10–15 credible current products** across `>=4` brands spanning the credible entry floor through the relevant ceiling (include artisan/luxury territory only when it is a real part of the requested market; shrink only when hard constraints or market sparsity justify it). Map the underlying **design/value families** first—never assume price alone defines the segment.
3. **Normalize price posture before clustering:** Apply `evaluate-pricing-and-sellers.md` to establish defensible normal street pricing (USD, ships to US) for mapped products. Never anchor tier placement on MSRP, one-off flash sales, clearance liquidation, or anomalous listings—track temporary sale opportunities separately when they create cross-tier value.
4. **Construct and validate tiers (`3–5` provisional regions, or parallel tracks):**
   - Derive boundaries from observed normalized price clusters and real capability, build, ownership, or craft shifts—never round-number dollar buckets or hardcoded timeless bands.
   - **Parallel value tracks:** When `domain-lenses.md` (especially Craft/Luxury/Enthusiast goods) shows overlapping functional vs. craft/collector tracks, present parallel tracks explicitly instead of forcing every item onto one ascending functional ladder.
   - **Tier validity test:** Every normal tier must satisfy all five checks: (1) `>=2` credible products occupy it (unless a legitimate sparse artisan/collector tier); (2) coherent buyer proposition; (3) extra spend buys at least one concrete material gain over the lower option; (4) boundary is not merely an arbitrary round number; (5) distinction holds under normalized street pricing rather than one temporary sale. Merge weak/cosmetic tiers; if `<2` valid regions remain after a refinement challenge pass (checking boundary items, omitted segments, sale distortions, and whether apparent jumps are real), collapse to one market region and say the category does not support useful tiering.
5. **Select tier representatives & handle user budgets:**
   - Within each valid tier/track, apply hard gates and pick **1 primary representative** + **0–1 alternative** (only if it represents a genuinely different design/tradeoff—never near-duplicates). Representatives must *explain* the tier, not merely fall inside its dollar band.
   - Never populate a cheap tier with a materially bad or unsuitable product; warn explicitly if the user's budget sits below the credible market floor. When a user supplies a ceiling, distinguish best-at/below-budget from best-overall-value, and add a stretch option only if the user is flexible and the extra spend buys a concrete gain.
   - Keep cross-tier coherence: do not repeat a product across tiers unless explicitly labeled bridge/sale-dependent/stretch.
6. **Analyze marginal spend, diminishing returns & live offers:**
   - For every meaningful step up, trace: `extra spend -> design/execution change -> observed behavior/ownership effect -> what does NOT improve -> who stops vs. who moves up`.
   - Identify where functional returns flatten vs. where craft/aesthetics/collector escalation continues (per `evaluate-pricing-and-sellers.md` and `domain-lenses.md`).
   - Verify current US-shipping pricing and reputable seller/channel notes for recommended representatives.

## Output Contract
Emit the structure inside `<output_template>`, replacing all `{{...}}` slots. Keep temporary sale/clearance notes visually distinct from normal tier placement. Omit internal discovery lists and normalization ledgers unless asked.

<output_template>
## Market Map
{{Concise summary of the meaningful design/value families, overall normalized USD span, parallel value tracks if applicable, and any current sale/clearance distortions.}}

## Price Tiers
{{One scannable Markdown table with columns: Tier / Track & Normal USD Range | Buyer Proposition | Primary Representative (+ Optional Distinct Alt) | Material Gain Over Tier Below | Biggest Remaining Compromise.}}

## What Each Step Up Buys
{{For each meaningful step up or parallel track jump:}}
- **{{Lower Tier}} -> {{Higher Tier}} (+~${{delta}}):**
  - **What materially improves:** {{concrete capability/build/ownership/craft gain and why}}
  - **What does not materially improve:** {{unchanged aspects}}
  - **Stop vs. spend more:** {{who should stay lower vs. who benefits from stepping up}}

## Diminishing Returns
{{Where functional/ownership returns flatten in this market, and what extra spend increasingly buys past that point (refinement, specialization, craft, aesthetics, prestige).}}

## Current Buying Notes
{{Live USD price checks, reputable US-shipping seller/channel notes, and any temporary deals that change practical cross-tier value without redefining normal tiers.}}

## Budget-Specific Recommendation
{{Include when the user provided a budget ceiling/target: best fit at/below budget, market-floor warning if relevant, and stretch option only if justified. Omit if no budget was given.}}

## Sources
{{Concise citations/links supporting tier structure, product claims, and live pricing. If no live browsing occurred, state so plainly and omit invented links.}}
</output_template>
