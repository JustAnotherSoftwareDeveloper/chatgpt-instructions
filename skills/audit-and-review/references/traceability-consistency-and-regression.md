# Traceability, Cross-Document Consistency, And Regression Review

Apply IEEE 29148 / INCOSE bidirectional requirements traceability, authority-graph reconciliation, and change-impact review when auditing specifications, refactored instruction systems, multi-document packages, or revisions.

## Bidirectional Requirements Traceability

For complex, requirement-sensitive, or substantially revised artifacts, test traceability in both directions rather than relying on overall length or word-level similarity as a proxy for semantic parity:

- **Forward traceability (Source / Requirements -> Artifact):** Verify every binding requirement, locked decision, constraint, default, exception, and critical source fact is faithfully represented. Hunt specifically for:
  - Omitted requirements or dropped hard constraints.
  - Quietly weakened obligations ("must" softened into "consider" or "should").
  - Altered defaults, missing edge-case exceptions, or lost functionality.
  - Unrepresented authoritative source constraints or forgotten user overrides.
- **Backward traceability (Artifact -> Source / Justification):** Verify every substantive claim, rule, feature, or obligation traces to an authorized requirement, source, or explicit user goal. Hunt specifically for:
  - Invented requirements or unrequested functionality (scope creep / gold-plating).
  - Inferred details presented as established facts or accepted rules.
  - Additions that contradict explicit constraints or reintroduce rejected alternatives.
- Distinguish deliberate, authorized changes from accidental loss, and distinguish completeness within stated scope from unbounded comprehensiveness. For major revisions, conduct a requirement-by-requirement parity matrix when stakes justify it.

## Internal Consistency & Authority-Graph Reconciliation

Across sections of one artifact or across multi-file document/instruction systems, map where each rule, figure, definition, or policy is authoritatively owned:

- **Detect competing authorities:** Identify conflicting claims, rules, defaults, definitions, dates, figures, scope boundaries, broken cross-references, undefined decision conditions, circular dependencies, or unacknowledged assumption shifts.
- **Resolve Single Source of Truth (SSOT) & precedence:** Identify which document, contract, or layer governs when two files disagree (such as an executed contract over a summary memo, or a parent policy over a derived template), and trace whether inheritance/precedence clauses actually match operational behavior.
- **Harmful duplication vs. legitimate restatement:** Separate conflicting duplicate authorities (which cause split-brain drift) from intentional context-specific restatements or helpful signposts—preserving useful local context unless it creates contradiction or maintenance risk.
- **Assess real consequence:** Evaluate what actually breaks or misleads because of an inconsistency instead of treating every benign wording difference as a material defect.

## Regression And Change-Impact Review

When reviewing diffs, refactored instructions, or revised deliverables against prior versions:

- Compare **current version**, **prior version**, **applicable requirements**, and **stated change objectives** side by side.
- Check for silent regressions: removed constraints or negative boundaries, lost exceptions during compression, reintroduced historical bugs, broken internal links, altered assumptions, unintended side effects, or added complexity without commensurate value.
- **Separate pre-existing from introduced defects:** Never presume the prior baseline was defect-free; label whether each finding pre-dated the revision or was introduced by it so remediation targets the right change.
- **Verify root fixes and adjacent stability:** Confirm that accepted fixes corrected the underlying deficiency—not merely reworded the flagged sentence—and inspect closely coupled unaffected behavior for collateral regressions.
