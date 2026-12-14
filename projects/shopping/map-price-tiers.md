---
name: map-price-tiers
description: Maps live physical-goods price bands, good/better/best tiers, parallel value tracks, marginal-spend step-ups, and diminishing-returns boundaries. Use when the user asks for price tiers, price bands, good/better/best comparisons, comparing multiple budget levels, or "what does spending more actually buy?". Do not use for a single budget ceiling like "best X under $150" (use research-products), brand/retailer analysis (use research-vendors), or single-product checks (use quick-check).
compatibility: Always composes with research-shopping and evaluate-pricing-and-sellers; consults domain-guides as relevant research assistance.
metadata:
  version: "1.3"
  scope: "pricing-tiers"
---

# Map Price Tiers & Marginal Spend

## Mandatory Steps (Do Not Skip)

1. **Scope & load supporting skills:** Capture product context, use case, hard constraints, any budget ceiling/target (strict ceilings are hard gates unless flexibility is signaled), preference overrides, and condition/US-shipping exceptions. Load `research-shopping.md` and `evaluate-pricing-and-sellers.md` (live pricing/availability is always in scope), and consult relevant section(s) of `domain-guides.md` as research assistance (multiple domains may combine).
2. **Scan the live market broadly (`research-shopping.md`):** Start around **10–15 credible current products** across `~4+` brands from credible entry floor through the relevant ceiling (flexible starting heuristic—expand if unexplored segments or lesser-known engineering equivalents appear; shrink if the market is genuinely narrow; never pad). Apply anti-bias discovery (include lesser-known makers and alternative architectures) and lightweight assessment before dropping non-hard-gate candidates. Map design/value families first—never assume price alone defines the segment.
3. **Normalize prices & validate tiers (starting around `3–5` regions or parallel tracks):**
   - Normalize mapped products to defensible normal street pricing (USD, ships to US) under `evaluate-pricing-and-sellers.md`—never anchor tiers on MSRP, flash sales, or clearance (note temporary cross-tier sale distortions separately).
   - **Parallel tracks:** In craft, luxury, or enthusiast markets where functional and craft/collector spend diverge, present parallel value tracks instead of forcing one ascending functional ladder.
   - **Tier validity test:** Every normal tier needs `>=2` credible products (unless a legitimate sparse artisan/collector tier), a coherent buyer proposition, a concrete material gain over the lower option at normal street pricing (never an arbitrary round number or spec-name bump), and survival through a refinement challenge pass. Merge weak tiers; if `<2` valid regions survive, collapse to one market and state tiering is unhelpful.
4. **Pick representatives & address budgets:** Within each valid tier/track, apply hard gates, verify corroborated performance/review/reliability support until `research-shopping.md`'s stopping condition is met, and pick **1 primary representative** + **0–1 distinct-tradeoff alternative** (never near-duplicates, never a bad product to fill a cheap tier, no cross-tier repeats unless labeled bridge/sale/stretch). If the user gave a budget, show best at/below budget, warn if below the credible floor, separate best-under-budget from best-overall-value, and add a stretch pick only if flexible and concretely justified.
5. **Trace marginal spend & diminishing returns:** For every step up, trace `extra spend -> design/execution change -> real behavior/ownership effect -> what does NOT improve -> who stops vs. moves up`, actively weighing relevant `MAIN.md` purchasing preferences (durability, repairability, standardized/affordable spare parts, modularity, ecosystem independence, practical ownership costs, functional gain per dollar) as meaningful criteria. Identify where functional returns flatten vs. where craft/aesthetics/collector escalation continues, and include live US-shipping buying notes.

## Output Contract
Emit the structure inside `<output_template>`, replacing all `{{...}}` slots. Keep temporary sale/clearance notes visually distinct from normal tier placement.

<output_template>
## Market Map
{{Meaningful design/value families, normalized USD span, parallel value tracks if applicable, and any current sale/clearance distortions.}}

## Price Tiers
{{One scannable Markdown table: Tier / Track & Normal USD Range | Buyer Proposition | Primary Representative (+ Optional Alt) | Material Gain Over Tier Below | Biggest Remaining Compromise.}}

## What Each Step Up Buys
{{For each meaningful step up or track jump:}}
- **{{Lower Tier}} -> {{Higher Tier}} (+~${{delta}}):**
  - **What improves:** {{concrete capability/build/ownership/craft gain and why}}
  - **What does not improve:** {{unchanged aspects}}
  - **Stop vs. move up:** {{who stays lower vs. who benefits}}

## Diminishing Returns
{{Where functional/ownership returns flatten and what extra spend increasingly buys past that point.}}

## Current Buying Notes
{{Live USD checks, reputable US-shipping seller/channel notes, and temporary deals creating cross-tier value without redefining normal tiers.}}

## Budget-Specific Recommendation
{{Include only if the user gave a budget ceiling/target: best at/below budget, floor warning if relevant, stretch pick only if justified.}}

## Sources
{{Concise citations/links. If no live browsing occurred, state so plainly and omit invented links.}}
</output_template>
