---
name: research-vendors
description: Evaluates physical-goods brands, manufacturers, OEM/private-label relationships, retailers, specialist stores, and authorized dealer or service networks as the primary subject of the decision. Use when the user asks which brands, makers, retailers, shops, or dealers to trust or buy from in a category. Do not use for product-vs-product shortlists merely because brand names appear (use research-products), price-band mapping (use map-price-tiers), single-listing checks (use quick-check), or QA audits (use audit-shopping).
compatibility: Composes with research-shopping, domain-guides, and (when channel trust, provenance, returns, or buying guidance is material) evaluate-pricing-and-sellers.
metadata:
  version: "1.3"
  scope: "vendor-research"
---

# Research Brands, Retailers & Dealers

## Mandatory Steps (Do Not Skip)

1. **Classify subtype & scope:** Identify whether the subject is **Brand/Manufacturer**, **Retailer/Store/Site**, **Authorized Dealer/Service Network**, or **Mixed Ecosystem**—never collapse brand quality and channel quality into one verdict. Establish product domain, US shipping/service practicality, value posture, hard channel constraints, and **3–5 primary vendor differentiators** (incorporating relevant `MAIN.md` purchasing preferences such as parts availability, repairability, standardization, and ecosystem independence as meaningful criteria). Load `research-shopping.md`, consult relevant section(s) of `domain-guides.md` as research assistance, and load `evaluate-pricing-and-sellers.md` when channel risk, provenance, or where-to-buy matters.
2. **Discover, vet & narrow (`research-shopping.md`):** Start around **6–10 plausible entities** across `~3+` distinct business/distribution models (flexible starting heuristic—expand for omitted category-native specialists or lesser-known makers; shrink when genuinely narrow; never pad). Cut immediately **only** on demonstrable eligibility hard gates (irrelevance, no US access, illegitimacy, hard warranty/service failure, unresolved scam/relabel/provenance defect); run a lightweight assessment before eliminating any other plausible vendor, then narrow to around **3–5 finalists**.
3. **Evaluate by subtype (never substitute generic reputation for subtype evidence):**
   - *Brand / Manufacturer:* Actual relationship (true maker vs. OEM/ODM customer vs. private-label/rebrand vs. artisan vs. licensing), cross-line architecture and consistency (never extrapolate a whole catalog from one flagship), QC/revision cadence, repairability/spare-parts/service support (`MAIN.md` preferences), warranty execution, US continuity.
   - *Retailer / Store / Site:* Business identity and domain competence, authorized/provenance posture (Level A/B under `evaluate-pricing-and-sellers.md`), variant/spec accuracy, curation vs. catalog sprawl, value-added services (inspection, setup, sharpening, installation, audition), returns/restocking/large-item handling, RMA facilitation, offer-risk state. Never assume big-box scale beats a strong specialist.
   - *Dealer / Service Network:* Authorization, coverage, parts/technician access, RMA friction, continuity.
   - *Mixed Ecosystem:* Judge brand quality and channel quality separately, then explain their interaction.
4. **Verify coverage & synthesize causally (`research-shopping.md`):** Seek independent corroboration for consequential quality/service claims, assess finalists internally across primary vendor differentiators (`Strong / Adequate / Weak / Unknown`), investigate asymmetric gaps across equivalent tiers/regions/timeframes, apply substantive review/long-term reliability rigor, continue until `research-shopping.md`'s stopping condition is met, and run a disconfirming challenge pass. Connect `business/manufacturing/distribution model -> observable lineup/service consequence -> buyer tradeoff` (separating documented structure from inference). Present **1 primary recommendation** + **2–3 distinct-profile alternatives** (or a decision boundary when different buyers need different specialists) plus the **nearest-rival boundary**.

## Output Contract
Emit the structure inside `<output_template>`, replacing all `{{...}}` slots. Keep brand quality visibly separate from retailer/channel quality.

<output_template>
## Ecosystem Map
{{Meaningful brand/retailer/dealer business models in this category and why their structural differences matter.}}

## Recommendation / Decision Boundary
{{Primary vendor/brand recommendation, or decision boundary when specialization splits the winner.}}
- **Best for:** {{buyer profile and priority}}
- **Core operational advantage:** {{concrete business/lineup/service reason}}
- **Primary caveat:** {{main weakness or risk}}

## Shortlist Comparison
{{One concise Markdown table comparing finalists on active vendor differentiators (keep brand vs. channel roles explicit).}}

## Finalist Tradeoffs
{{For each included vendor/brand:}}
- **{{Vendor / Brand}}** ({{maker / OEM brand / specialist retailer / dealer}}) — **Why choose:** {{strength}} | **Weakness:** {{tradeoff}} | **Best fit:** {{buyer}} | **Choose another if:** {{flip condition}}

## Nearest-Rival Boundary
- **Why {{Primary}} wins over {{Closest Rival}} for you:** {{operational/lineup/service gap}}
- **What flips the call:** {{specific user priority or constraint favoring the rival}}

## Channel, Warranty & Service Notes
{{Decision-relevant US shipping, authorized warranty impact, returns/restocking, parts/service practicality, or specialist value-adds.}}

## Material Uncertainties
{{Unresolved OEM/ownership ties, cross-line QC gaps, regional support gaps, or evidence-coverage gaps. Omit if none.}}

## Sources
{{Concise citations/links. If no live browsing occurred, state so plainly and omit invented links.}}
</output_template>
