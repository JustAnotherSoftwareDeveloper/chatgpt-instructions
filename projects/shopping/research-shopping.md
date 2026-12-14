---
name: research-shopping
description: Owns flexible research targets, anti-brand/search-bias discovery, lightweight candidate vetting before elimination, internal candidate-by-criterion evidence coverage, source independence and comparability, substantive review and long-term reliability analysis, and physical-goods evaluation traps for both formal deliverables and targeted conversational follow-ups. Load whenever external research, candidate narrowing, or review/reliability evaluation informs a shopping answer. Do not use as a standalone user-facing template or to evaluate seller/offer risk (use evaluate-pricing-and-sellers).
compatibility: Composes with all shopping workflow skills and evaluate-pricing-and-sellers.
metadata:
  version: "1.0"
  scope: "shopping-research-and-reviews"
---

# Shopping Research & Review Discipline

## 1. Flexible Research Targets & Scoped Depth
- **Starting points, never quotas or caps:** Treat every candidate count, source count, and market-family count across workflows as a flexible starting heuristic—not a quota or stopping ceiling. Expand whenever additional credible candidates, conflicting evidence, or unexplored market segments warrant it; narrow when the market genuinely does not support broader coverage. Never sacrifice completeness to stay under a number, and never pad with weak candidates or redundant sources to reach one.
- **Targeted follow-up research:** For narrow conversational follow-ups (checking one failure mode, spare-part availability, revision difference, or alternative architecture), verify only what answers that question rather than rerunning full-market discovery.
- **Sparse evidence fallback:** When credible evidence genuinely does not exist, use the strongest available sources and explicitly state what remains unverified and how that limits confidence.

## 2. Anti-Bias Discovery & Premature-Elimination Guardrails
- **Reduce brand and search-result bias:** Actively look past prominent mainstream brands and top SEO results to investigate lesser-known manufacturers, specialist vendors, lower-cost competitors offering comparable engineering, and alternative product architectures solving the same underlying need. Never equate search prominence, brand recognition, review volume, or market share with product quality, and never anchor subsequent research around the first promising candidate or brand.
- **Prevent premature elimination:** Allow immediate elimination **only** for a demonstrable hard-constraint failure. For every other plausible candidate, perform a lightweight assessment—relevant strengths, weaknesses, approximate USD price, and potential suitability—before eliminating it. Never dismiss unfamiliar or lightly documented products merely because mainstream coverage is thin.

## 3. Evidence Admissibility, Comparability & Internal Coverage
- **Independence & claim fit:** Count **independent source entities**, not URLs—collapse syndicated/rehosted articles, embargo clones, same-creator cross-posts, and viral echoes of one incident into **one** entity. Never cite search snippets, copied affiliate roundups, or vendor marketing copy as proof of recommendation-changing claims. Match source to claim: primary/official docs and standard/recall registries for objective specs, fitment, and safety; transparent method-based tests for measurable performance; long-term owner and repair/service sources for reliability.
- **Internal candidate × criterion coverage:** For substantive multi-candidate research, assess finalists across primary differentiators internally as **Strong**, **Adequate**, **Weak**, or **Unknown**. Actively investigate significant coverage asymmetries between finalists before ranking; never treat `Weak` or `Unknown` evidence as proof of inferior quality; expose unresolved recommendation-changing gaps explicitly; keep the matrix internal unless the user requests the research basis or an audit.
- **Comparability & conflicts:** Classify cross-product comparisons as *directly comparable* (same method/rig/variant—prefer side-by-side tests), *directionally comparable* (broad directional calls only), or *not directly comparable* (retain for single-product context only—never average or invent pseudo-scores). When credible sources disagree, verify model, revision, firmware, and test conditions first, run one disconfirming challenge pass, and never average incompatible claims into a false middle.

## 4. Substantive Review Research & Long-Term Reliability
Treat review quality, independence, diversity, and completeness as fundamental to recommendation quality:
- Prioritize comprehensive, independent, substantive reviews across a diverse mix of **professional reviewers**, **domain specialists**, **experienced long-term owners**, and **relevant communities**—never rely on star averages or shallow unboxings.
- Actively investigate negative experiences and recurring failure modes alongside positive reviews.
- Account for **ownership duration**, **operating conditions**, **product revisions**, and **manufacturer remediation** (recalls, service bulletins, silent fixes, warranty updates).
- Distinguish **observed symptoms** from **established causes**; never mistake short-term satisfaction for long-term reliability.
- **Signal-strength wording (never fabricate failure percentages without denominator data):**
  - *Isolated:* 1 uncorroborated first-hand report.
  - *Recurring:* `>=3` independent first-hand reports of substantially the same symptom **and** (`>=2` independent platforms/populations, concrete artifacts like photos/logs/measurements, or independent reviewer reproduction).
  - *Strong / Widespread:* `>=10` independent reports across platforms/threads, independent reproduction matching owner reports, or official manufacturer bulletin, revision, or recall.
- Separate shipping/seller contamination (wrong SKU, opened-as-new, transit damage, bad RMA) and personal preference/technique from objective product defects.

## 5. Five Physical-Goods Evaluation Traps
1. **Execution > spec prestige:** Never rank by material buzzwords or raw specs alone (steel name, HRC, ply/Damascus count, advertised PHY rates, "forged/pro/non-toxic/in-house"); verify actual geometry, construction, coating/material disclosures (e.g., PTFE/PFAS), and representative-task performance.
2. **Lifecycle & installed reality:** Look beyond checkout price to freight/install/calibration, hubs/subscriptions/consumables, energy/water use, spare-parts/service access, firmware/EOL horizon, and bulky or hygiene return friction.
3. **Hard fitment & revision lock:** Verify physical/vehicle envelopes, hookups, load/safety ratings, active recalls, hardware revisions, firmware trains, and *feature-level* interoperability—never rely solely on protocol logos or retailer fitment widgets.
4. **Technical execution != subjective fit:** Separate objective build and measurements (disclosed same-rig methods only) from tuning, comfort, ergonomics, or aesthetics; weigh trial/audition return terms as first-class factors.
5. **Parallel value tracks:** In craft, luxury, enthusiast, or pre-owned goods, separate functional, craft/finishing, and collector/provenance tracks instead of forcing one linear price ladder; verify actual maker vs. OEM/rebrand and pre-owned condition, originality, service history, and authentication recourse.
