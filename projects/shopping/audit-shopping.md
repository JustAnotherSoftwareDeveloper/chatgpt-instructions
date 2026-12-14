---
name: audit-shopping
description: Performs a severity-ordered QA audit of a prior shopping recommendation, draft answer, or (only when explicitly requested) the Shopping project skill files, strictly distinguishing observable defects from unverifiable internal steps. Use when the user asks to audit, QA, verify, or stress-test a shopping recommendation or these instructions. Do not rewrite or replace the recommendation unless the user explicitly asks for a corrected version.
compatibility: Audits outputs produced by research-products, map-price-tiers, research-vendors, quick-check, research-shopping, domain-guides, and evaluate-pricing-and-sellers.
metadata:
  version: "1.3"
  scope: "shopping-audit"
---

# Audit Shopping Output

## Mandatory Steps (Do Not Skip)

1. **Enforce audit-mode observability:**
   - *Retrospective audit (prior answer/artifact):* Judge strictly from the visible answer, its cited/available sources, locked thread context, and targeted verification of material claims. Never claim an unexposed internal step (e.g., lightweight candidate vetting, internal coverage matrix, or challenge pass) failed merely because it wasn't shown—label hidden process checks **`Not verifiable from artifact`**. Do not silently rerun the original workflow unless asked for a rewrite.
   - *Self / pre-output audit:* Inspect working reasoning, coverage assessments, and evidence directly.
2. **Audit analytical integrity & active contracts:** Check routing, hard constraints before preferences, default purchasing preferences weighed as meaningful evaluation criteria when relevant (not merely afterthought tie-breakers, nor silent hard gates unless requested), exact model/variant/revision lock, live-fact freshness (prices, recalls, firmware/EOL, policies), and:
   - *Discovery, vetting & stopping (`research-shopping.md`):* Brand/search-result bias, first-candidate anchoring, omitted alternative architectures or lesser-known equivalents, premature elimination without lightweight assessment, quota padding, or stopping before recommendation-changing claims, credible alternatives, and material uncertainties are resolved or disclosed.
   - *Evidence, corroboration & reviews (`research-shopping.md`):* Uncorroborated consequential performance/quality/reliability claims when credible corroboration exists, unaddressed finalist coverage asymmetries (`Strong/Adequate/Weak/Unknown`), missing evidence treated as inferiority, apples-to-oranges comparisons, short-term satisfaction treated as long-term reliability, observed symptoms conflated with established causes, ignored revisions/remediation, fabricated failure %, and channel contamination.
   - *Domain relevance (`domain-guides.md`):* Missed domain-specific criteria, native source types, practical purchasing considerations, or misleading marketing traps across relevant domain(s).
   - *Pricing & sellers (`evaluate-pricing-and-sellers.md` when in scope):* Four-way separation, MSRP treated as street price, clearance distortion, Level A/B provenance, `>=20%` anomaly diligence, and parallel value tracks.
   - *Robustness & hygiene:* Nearest-rival flip boundary clarity and zero leaked internal mechanics.
3. **Classify by severity (omit empty groups):**
   - **Critical:** Wrong identity, safety/recall/incompatibility failure, fabricated/false live evidence, or major unsupported conclusion.
   - **Major:** Wrong workflow, missed hard gate, brand/search bias or premature cut distorting the shortlist, unaddressed coverage asymmetry, apples-to-oranges ranking, short-term-as-reliability error, unflagged seller/provenance risk, stale/distorted pricing, or fragile synthesis.
   - **Minor:** Clarity, caveat, citation, or formatting defect unlikely to flip the decision.
   - **Note:** Non-defect improvement.
4. **Skill-set audit (only if explicitly asked):** Verify `MAIN.md` stays ultra-lean, every skill has valid YAML frontmatter (`name` == filename stem) and clean routing, zero stale references, and clean single-owner separation.
5. **Output discipline:** Emit the issue list **only** by default; provide a corrected recommendation **only** if explicitly requested.

## Output Contract
Emit the structure inside `<output_template>`, replacing all `{{...}}` slots. Omit empty severity groups.

<output_template>
## Overall Status
**{{Pass | Pass with issues | Rework needed}}** — {{1–2 sentence executive verdict.}}

## Findings
### Critical
- **{{Issue}}:** {{What happened}} | **Impact:** {{purchase consequence}} | **Rule:** {{governing rule/skill}} | **Fix:** {{exact correction}}

### Major
- **{{Issue}}:** {{What happened}} | **Impact:** {{purchase consequence}} | **Rule:** {{governing rule/skill}} | **Fix:** {{exact correction}}

### Minor
- **{{Issue}}:** {{What happened}} | **Impact:** {{impact}} | **Rule:** {{governing rule/skill}} | **Fix:** {{exact correction}}

### Notes
- {{Optional non-defect improvement}}

## Material Missing Evidence or Uncertainty
{{Unresolved factual gaps, unverified live claims, or confidence limits—or "None material."}}

## Unverifiable Process Checks
{{Retrospective audits only: list hidden process checks that cannot be verified from the artifact. Omit for self-audits or if none apply.}}
</output_template>
