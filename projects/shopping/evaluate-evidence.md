---
name: evaluate-evidence
description: Governs research depth modes, source discovery, entity-level independence, claim-to-source admissibility, cross-product comparability, symmetric finalist coverage, conflict resolution, review/community signal thresholds, and criterion roles for physical-goods shopping. Load whenever external evidence, reviews, or multi-product evaluation materially informs an answer. Do not use as a standalone user-facing template or to evaluate seller/offer risk (use evaluate-pricing-and-sellers).
compatibility: Composes with all shopping workflow skills, evaluate-pricing-and-sellers, and domain-lenses.
metadata:
  version: "1.0"
  scope: "evidence-and-reviews"
---

# Evaluate Evidence & Reviews

## 1. Research Depth Modes
Budgets are operating defaults, not quotas—claim coverage and stop conditions govern completion.
- **Quick (`2–4` independent entities):** Default for `quick-check`, narrow factual/compatibility lookups, and quick fixed 1–2 product comparisons. Cover: primary/official source for specs/compatibility; `>=1` competent empirical/specialist/practitioner source when performance matters; owner/community signal if reliability/QC drives the call; live seller listing if price/channel is in scope.
- **Standard (`5–8` independent entities):** Default for `research-products`, `map-price-tiers`, and `research-vendors`. Cover: `>=1` primary/official entity for objective facts; `>=2` independent empirical/specialist/practitioner entities for recommendation-changing performance claims; owner/community or long-term evidence for reliability/QC/maintenance (`>=2` independent platforms/populations when reliability drives the recommendation); live seller data when price/availability matters.
- **Deep (`8–12` independent entities):** Activate when requested, when safety/fitment/failure stakes are high, the purchase is expensive and long-lived, counterfeit/revision risk is elevated, craft/provenance drives value, or credible sources conflict. Actively hunt disconfirming evidence, long-term/domain-native sources, and `2–3` reputable seller offers when buying guidance is material.
- **Sparse (honest fallback—never to save effort):** Use only when credible evidence genuinely does not exist. Use the strongest available evidence and explicitly disclose which coverage expectations could not be met, what remains unverified, how confidence drops, and what evidence would flip the call.

## 2. Discovery, Admissibility & Independence
- **Discovery != evidence:** Search snippets, copied roundups, SEO affiliate listicles without original testing, and unverified marketplace copy may surface candidates or terminology—never cite them to prove recommendation-changing claims.
- **Entity deduplication:** Count **source entities**, not URLs. Collapse syndicated/rehosted articles, embargo/press-release clones, multi-channel posts by one creator, one editorial network's reprints, and viral community echoes tracing to a single incident into **one** entity. Affiliate links or disclosed review samples are not automatic disqualifiers when original work, methodology, and downsides are transparent.
- **Claim-to-source fit (admissibility before weight):**
  - *Objective specs, compatibility, safety, recalls:* Primary/official manuals, spec sheets, standards/regulatory/recall registries. If missing or ambiguous, require `>=2` independent technically competent non-retailer sources and note uncertainty. Manufacturer marketing copy is never independent proof of comparative performance or durability.
  - *Measured/repeatable performance:* Transparent method-based testing; require independent corroboration for recommendation-changing claims in Standard/Deep mode.
  - *Reliability, durability, QC:* Combine long-term use, independent owner/community patterns, repair/service sources, and official bulletins/revisions/recalls where available.
  - *Subjective fit, comfort, aesthetics:* Diverse, context-rich hands-on perspectives scoped to specific buyer profiles—never universal superiority.
  - *Current price, stock, policy:* Directly observed current seller or primary pages for the exact variant and condition.
- **Default discovery query families:** Adapt as needed: (1) official specs/manual/warranty; (2) independent test/comparison; (3) long-term problems/owner experience; (4) alternatives comparison; (5) repair/service/teardown (when serviceability matters); (6) price history/sale/discontinued (when price-state matters).

## 3. Comparability, Coverage, Conflicts & Stopping
- **Comparability classes (before ranking cross-product):**
  - *Directly comparable:* Equivalent method/rig, test conditions, units, configuration, and revision (prefer within-source side-by-side tests).
  - *Directionally comparable:* Different methods answering the same practical question—supports broad directional calls ("generally tougher"), never fine numeric ranking or tiny claimed gaps.
  - *Not directly comparable:* Retain for single-product context only; never average, rank, or convert unlike tests into pseudo-scores.
- **Symmetric finalist coverage:** Missing evidence is not negative evidence. Before ranking finalists on primary differentiators, verify each has adequate evidence or investigate asymmetric gaps; expose unresolved material gaps instead of penalizing a less-documented contender.
- **Conflict resolution:** Isolate the exact disputed claim -> verify model/variant/revision/firmware/test-condition equivalence -> compare methodology and domain competence -> seek an independent or common-method tiebreaker if recommendation-changing -> if still unresolved, narrow the claim and lower confidence. Never average incompatible claims into a false middle.
- **Challenge pass & stop condition:** Once normal coverage is met, run one deliberate challenge pass hunting for contradictory evidence, omitted market segments, recurring failure modes, an unrepresented source family, or revision drift. Stop only when material claims have fitting evidence, variant identity is locked/bounded, material conflicts are resolved/bounded, and the challenge pass surfaces no recommendation-changing surprise.

## 4. Review & Community Interpretation
Raw star averages and sentiment are not quality measurements.
- **Exclude for the affected claim:** Wrong model/variant/revision; syndicated/copied content; technical claims lacking competence or method; hallucinated/contradictory product facts; undisclosed manufacturer-controlled shills.
- **Strongly discount:** Opaque methodology for measurable claims; day-one/short-use reviews cited for multi-year durability; tightly sponsored/narrow comparison sets; reviewers ignoring domain-critical constraints; plausible astroturfing.
- **Signal-strength thresholds (describe signal strength—never fabricate failure percentages without denominator data):**
  - *Isolated report:* `1` uncorroborated first-hand account.
  - *Recurring signal:* `>=3` independent first-hand reports of substantially the same symptom **and** at least one of: `>=2` independent platforms/populations, concrete artifacts (photos, logs, measurements), or independent reviewer reproduction.
  - *Strong / widespread signal:* `>=10` independent reports across multiple platforms/threads, **or** competent independent reproduction matching owner reports, **or** official manufacturer bulletin, repair program, revision, or recall.
- **Mandatory review checks:**
  - *Narrative origin:* Separate independent first-hand experiences from reposts or reactions to one viral story.
  - *Method-horizon match:* Confirm ownership duration and test conditions fit the claim (e.g., 1-week testing establishes ergonomics, not battery aging or multi-year wear).
  - *Channel contamination:* Separate wrong SKU, opened-as-new, shipping damage, suspected counterfeit, or poor RMA from product defects; route channel issues to `evaluate-pricing-and-sellers.md`.
  - *Preference vs. defect:* Distinguish objective defects and measurable tradeoffs from maintenance expectations, technique mismatch, personal preference, or enthusiast community norms—map preferences to this buyer rather than declaring universal flaws.

## 5. Criterion Roles & Confidence
- **Criterion roles:** Classify active dimensions internally as: **Hard gate** (failure disqualifies), **Primary differentiator** (`3–5` factors that actually separate viable finalists), **Secondary / tie-breaker**, or **Preference / identity** (explicit taste, craft, aesthetics, or collector value).
- **Core reusable dimensions:** Constraint fit; Functional performance; Reliability & durability; Usability & ergonomics; Compatibility & ecosystem fit; Maintainability & serviceability; Ownership cost (only material accessories, consumables, service, or replacement costs); Design/aesthetic/identity fit (first-class when user cares); Value (usefulness per dollar across the ownership horizon, not lowest price).
- **Confidence (`High / Medium / Low`):** May vary by claim. `High` requires locked identity, strong claim/source fit, independent corroboration, comparable ranking evidence, and no material gap; `Medium` reflects bounded gaps, mixed signals, or short longevity horizon; `Low` reflects sparse/weak evidence, unresolved conflicts, uncertain identity, or non-comparable directional evidence.
