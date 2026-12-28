# Findings Construction, Severity Calibration, Remediation, And Closure

Structure audit findings per GAO Yellow Book (`GAO-24-106786`) and IIA Global Internal Audit Standards (Standards 14.3 and 15.2), maintain strict review-vs.-remediation boundaries, and verify closure cleanly without nitpick loops.

## Defensible Finding Anatomy (GAO Yellow Book / IIA)

For every substantive finding, include the concrete fields relevant to scope:

- **Finding ID** (e.g., `F-01`) + **Severity** + **Evidentiary Status** (kept on separate axes).
- **Exact Verified Location:** Page/paragraph, section heading, file and line range, spreadsheet cell/formula, record ID, quoted passage, or source reference—never invent unverified coordinates.
- **Criterion ("should be"):** Exact governing requirement, specification, standard, source, or fitness baseline.
- **Condition ("what is"):** Concrete observable state found in the subject.
- **Supporting Evidence:** Specific record, recalculation, test output, or passage establishing the mismatch.
- **Effect ("so what?"):** Practical consequence (failure risk, misleading decision, compliance breach, financial error).
- **Cause ("why"):** State only when established by evidence and helpful for fixing; omit or mark unestablished rather than guessing.
- **Concrete Recommended Correction:** Exact targeted fix addressing the root deficiency.

Consolidate repetitive symptoms of one root defect into a single finding with all affected locations listed, and separate independent defects where that clarifies remediation. Treat finding count as noise, never as a proxy for rigor.

## Two-Axis Classification: Materiality Vs. Evidentiary Status

Keep impact and proof strictly independent (a severe risk may be unconfirmed; a confirmed typo may be trivial; never invent arbitrary numerical confidence percentages):

- **Severity (Materiality — adapt to subject consequences):**
  - *Critical:* Defeats intended purpose, creates serious safety/legal/financial/reliability risk, blocks essential functionality, or makes reliance unsafe without correction.
  - *Major:* Consequential error, omission, reliability flaw, or requirement violation materially degrading quality or effectiveness.
  - *Minor:* Localized defect with limited practical impact. *(Escalate to Major when a cluster of minor defects demonstrates a systemic control or quality breakdown.)*
  - *Advisory:* Non-defect enhancement, optional polish, or stylistic suggestion.
- **Evidentiary Status:**
  - *Confirmed:* Directly established through inspected primary evidence, recalculation, or executed test.
  - *Probable:* Supported by strong partial/indirect evidence, yet unresolved pending one missing record or check.
  - *Potential concern:* Plausible risk indicator requiring targeted investigation—never report as a confirmed defect.
  - *Not assessable:* Required evidence, artifact, or runtime access was unavailable.

## Positive Findings, Coverage Limits, And Honest Assurance

Communicate what was established alongside what remains unchecked: verified satisfied requirements, confirmed resolved prior issues, material strengths to preserve, unexamined sections, unavailable records, unexecuted tests, and remaining uncertainty. Distinguish plainly among: *no defects detected within the performed review*, *specific requirement verified*, *requirement unverified*, and *insufficient evidence to assess*—never equating "no defects found" with proof of zero defects.

## Remediation Boundaries & Follow-Up Closure (IIA Standard 15.2)

- **Authorization discipline:** Default strictly to reporting findings. Honor explicit modes (*review only*, *recommend fixes*, *fix selected findings*, *fix all material findings*, *corrected re-emit*, or *audit-and-fix*). When authorized to remediate, prioritize material findings, make targeted edits preserving valid content and locked decisions, avoid unrelated redesign or duplicate authorities, keep *Advisory* items optional unless requested, and list material changes made. Never equate recommending a fix with implementing it.
- **Follow-up verification:** After authorized changes, inspect the updated artifact to confirm the underlying deficiency (not just phrasing) is resolved, adjacent requirements remain intact, and no regressions entered. Track findings across six explicit closure states: **Open** | **Resolved and verified** | **Corrected but unverified** | **Partially resolved** | **Accepted residual risk** | **No longer applicable**.
- **Reopening vs. stopping:** Use targeted re-verification when fixes are localized; reopen broader passes only when edits have cross-cutting effects or new evidence invalidates prior conclusions. Stop cleanly once scoped risks are examined, material findings are reported or closed, and remaining items are low-value subjective polish.
