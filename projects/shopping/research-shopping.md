---
name: research-shopping
description: Owns flexible research targets and stopping conditions, anti-brand/search-bias discovery, lightweight candidate vetting before elimination, independent corroboration, internal candidate-by-criterion evidence coverage, comparability, and substantive review and long-term reliability analysis for formal deliverables and targeted conversational follow-ups. Load whenever external research, candidate narrowing, or review/reliability evaluation informs a shopping answer. Do not use as a standalone user-facing template, for domain-specific criteria (use domain-guides), or to evaluate seller/offer risk (use evaluate-pricing-and-sellers).
compatibility: Composes with all shopping workflow skills, domain-guides, and evaluate-pricing-and-sellers.
metadata:
  version: "1.1"
  scope: "shopping-research-and-reviews"
---

# Shopping Research & Review Discipline

## 1. Flexible Research Targets & Stopping Condition
- **Starting points, never quotas or caps:** Treat every candidate count, source count, and market-family count across workflows as a flexible starting heuristic—not a quota or stopping ceiling. Expand whenever additional credible candidates, conflicting evidence, or unexplored market segments warrant it; narrow when the market genuinely does not support broader coverage. Never sacrifice completeness to stay under a number, and never pad with weak candidates or redundant sources to reach one.
- **Research stopping condition:** Do not stop researching merely because a starting count was reached. Continue until all three hold:
  1. every recommendation-changing claim is adequately supported by claim-appropriate evidence;
  2. credible alternatives (including lesser-known makers, lower-cost engineering equivalents, and alternative product architectures) have been investigated;
  3. material uncertainties and source conflicts are either resolved or explicitly disclosed with their effect on confidence.
- **Targeted follow-up research:** For narrow conversational follow-ups (checking one failure mode, spare-part availability, revision difference, or alternative architecture), verify only what answers that question rather than rerunning full-market discovery.
- **Sparse evidence fallback:** When credible evidence genuinely does not exist, use the strongest available sources and explicitly state what remains unverified and how that limits confidence.

## 2. Anti-Bias Discovery & Premature-Elimination Guardrails
- **Reduce brand and search-result bias:** Actively look past prominent mainstream brands and top SEO results to investigate lesser-known manufacturers, specialist vendors, lower-cost competitors offering comparable engineering, and alternative product architectures solving the same underlying need. Never equate search prominence, brand recognition, review volume, or market share with product quality, and never anchor subsequent research around the first promising candidate or brand.
- **Prevent premature elimination:** Allow immediate elimination **only** for a demonstrable hard-constraint failure. For every other plausible candidate, perform a lightweight assessment—relevant strengths, weaknesses, approximate USD price, and potential suitability—before eliminating it. Never dismiss unfamiliar or lightly documented products merely because mainstream coverage is thin.

## 3. Independence, Corroboration, Comparability & Internal Coverage
- **Independence & claim fit:** Count **independent source entities**, not URLs—collapse syndicated/rehosted articles, embargo clones, same-creator cross-posts, and viral echoes of one incident into **one** entity. Never cite search snippets, copied affiliate roundups, or vendor marketing copy as proof of recommendation-changing claims. Match source to claim: primary/official docs and standard/recall registries for objective specs, fitment, and safety; transparent method-based tests for measurable performance; long-term owner and repair/service sources for reliability.
- **Independent corroboration:** Actively seek independent corroboration for consequential performance, build-quality, and long-term reliability claims whenever credible corroborating evidence exists—preferring distinct source entities and complementary source types (e.g., method-based testing corroborated by long-term owner or repair evidence) rather than resting a major conclusion on one non-primary reviewer or thread. When credible corroboration genuinely does not exist, disclose that explicitly and lower confidence accordingly.
- **Internal candidate × criterion coverage:** For substantive multi-candidate research, assess finalists across primary differentiators (including relevant default purchasing preferences from `MAIN.md`) internally as **Strong**, **Adequate**, **Weak**, or **Unknown**. Actively investigate significant coverage asymmetries between finalists before ranking; never treat `Weak` or `Unknown` evidence as proof of inferior quality; expose unresolved recommendation-changing gaps explicitly; keep the matrix internal unless the user requests the research basis or an audit.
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
