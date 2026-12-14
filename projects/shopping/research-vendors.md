---
name: research-vendors
description: Evaluates physical-goods brands, manufacturers, OEM/private-label relationships, retailers, specialist stores, and authorized dealer or service networks as the primary subject of the decision. Use when the user asks which brands, makers, retailers, shops, or dealers to trust or buy from in a category. Do not use for product-vs-product shortlists merely because brand names appear (use research-products), price-band mapping (use map-price-tiers), single-listing checks (use quick-check), or QA audits (use audit-shopping).
compatibility: Composes with evaluate-evidence, evaluate-pricing-and-sellers, and domain-lenses.
metadata:
  version: "1.0"
  scope: "vendor-research"
---

# Research Brands, Retailers & Dealers

## Mandatory Steps (Do Not Skip)

1. **Classify vendor subtype(s) & scope:** Identify whether the subject is **Brand/Manufacturer**, **Retailer/Store/Site**, **Authorized Dealer/Distributor/Service Network**, or a **Mixed Ecosystem**—never collapse brand quality and buying-channel quality into one judgment. Establish product domain, US shipping/service practicality, value posture, hard channel constraints (authorized-only, domestic service, brick-and-mortar, return/audition needs), and **3–5 primary vendor differentiators**. Load `evaluate-evidence.md`, relevant `domain-lenses.md` archetype(s), and `evaluate-pricing-and-sellers.md` whenever channel trust, provenance, or buying guidance matters.
2. **Discover & map the ecosystem (`evaluate-evidence.md`):**
   - For broad mature ecosystems, discover **6–10 plausible entities** across `>=3` distinct business/distribution models (shrink only if the ecosystem or user set is narrow). Run one discovery challenge pass targeting omitted category-native specialists, credible criticism of likely finalists, and channel/service structures that alter tradeoffs.
   - Apply eligibility gates first: category relevance, US access/serviceability, business identity/legitimacy, lineup fit to user's budget/use, hard warranty/service constraints, and absence of unresolved scam/relabel/provenance defects. Narrow to **3–5 finalists**.
3. **Evaluate finalists by subtype (never substitute generic reputation for subtype evidence):**
   - *Brand / Manufacturer:* Actual relationship (true manufacturer vs. OEM/ODM customer vs. private-label/rebrand vs. artisan maker vs. licensing brand), category focus, product-line architecture and cross-line consistency (never infer the whole catalog from one flagship), QC/revision cadence, parts/support/warranty execution, distribution model, and US service continuity.
   - *Retailer / Store / Site:* Business identity and domain competence, authorized/provenance posture (verified via Level A/B under `evaluate-pricing-and-sellers.md`), variant/spec accuracy, curation quality vs. raw catalog size, value-added services (pre-ship inspection, setup, sharpening, installation, audition/demo), returns/restocking/large-item handling, RMA facilitation, order accuracy, and offer-risk state (`Exclude / High Risk / Acceptable / Preferred`). Do not assume large scale equals greater trust or expertise than a strong specialist.
   - *Dealer / Distributor / Service Network:* Official authorization, territory/coverage, parts and technician competence, warranty/RMA friction, access to exact configurations, and continuity.
   - *Mixed Ecosystem:* Evaluate brand quality and channel quality separately, then explain how they interact.
4. **Check symmetry & synthesize causally:**
   - Ensure comparable evidence across finalists (same product tier, region, and timeframe); never rank a vendor higher simply because more chatter exists about it. Apply `evaluate-evidence.md` review/community discipline and a disconfirming challenge pass.
   - Connect `business/manufacturing/distribution model -> observable lineup/service consequence -> buyer benefit/tradeoff`, separating documented business structure from inference.
   - Present **1 primary recommendation** + **2–3 distinct-profile alternatives** (or a clean decision boundary when specialization means no universal winner), plus the **nearest-rival boundary** stating what buyer priority flips the call.

## Output Contract
Emit the structure inside `<output_template>`, replacing all `{{...}}` slots. Keep brand quality visually distinct from retailer/channel quality. Omit internal records and coverage matrices unless requested.

<output_template>
## Ecosystem Map
{{Concise breakdown of the meaningful brand/retailer/dealer business models in this category and why their structural differences matter to the buyer.}}

## Recommendation / Decision Boundary
{{Lead with the primary vendor/brand recommendation, or the decision boundary if different buyers belong with different specialists.}}
- **Best for:** {{buyer profile and priority}}
- **Core operational advantage:** {{concrete business/lineup/service reason}}
- **Primary caveat:** {{main weakness or risk}}

## Shortlist Comparison
{{One concise Markdown table comparing finalists on the active vendor differentiators (keep brand vs. channel roles explicit).}}

## Finalist Tradeoffs
{{For each included vendor/brand:}}
- **{{Vendor / Brand}}** ({{actual role: maker / OEM brand / specialist retailer / dealer}}) — **Why choose:** {{core strength}} | **Weakness:** {{concrete tradeoff}} | **Best fit:** {{buyer}} | **Choose another if:** {{flip condition}}

## Nearest-Rival Boundary
- **Why {{Primary}} wins for you over {{Closest Rival}}:** {{operational/lineup/service difference}}
- **What flips the call:** {{specific user priority or constraint that favors the rival}}

## Channel, Warranty & Service Notes
{{Decision-relevant US shipping, authorized-dealer warranty impact, returns/restocking, parts/service practicality, or specialist value-adds.}}

## Material Uncertainties
{{Unresolved OEM/ownership ties, cross-line QC gaps, regional support questions, or sparse reputation evidence. Omit if none are material.}}

## Sources
{{Concise citations/links supporting lineup, authorization, policy, and reputation claims. If no live browsing occurred, state so plainly and omit invented links.}}
</output_template>
