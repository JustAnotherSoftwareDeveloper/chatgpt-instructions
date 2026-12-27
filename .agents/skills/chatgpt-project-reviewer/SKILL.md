---
name: chatgpt-project-reviewer
description: "Use when performing a read-only audit or conformance review of a ChatGPT Project under projects/<project>/ or all projects under projects/, publishing severity-ranked findings and a disposition to .audit/."
selection:
  role: owner
  tags:
    actions: [audit ChatGPT Project, review ChatGPT Project]
    inputs: [ChatGPT Project directory, MAIN.md, flat project files]
    outputs: [project audit report, severity-ranked findings, review disposition]
    topics: [ChatGPT Projects conformance, Instruction Hierarchy, chunk boundaries, memory isolation, prompt craft]
    environments: [ChatGPT Projects, projects directory]
    constraints: [read-only against projects, external audit report]
  use_when:
    - performing a read-only audit or conformance review of a ChatGPT Project under projects/<project>/
    - auditing all ChatGPT Projects under projects/ for conformance, contradictions, chunking, and prompt craft
  not_for:
    - editing, scaffolding, or compressing ChatGPT Project files under projects/ (use chatgpt-project-writer)
    - auditing Global ChatGPT Skills under skills/ (use chatgpt-skill-reviewer)
    - auditing OpenCode or coding-agent skills under .agents/skills/ (use skill-reviewer)
    - planning or slicing ChatGPT Project work (use chatgpt-project-planning)
class: operation
---

# ChatGPT Project Reviewer

Run a strictly read-only conformance and prompt-craft audit of one ChatGPT Project
under `projects/<project>/` or all projects under `projects/`, combining deterministic
`chatgpt-project-check --json` output with semantic review, and publish one report to
`.audit/<epoch-ms>-<project>-review.md`. Never create, modify, rename, or delete any
file under `projects/` (route remediation to `chatgpt-project-writer`).

## Normalize Input

Identify these inputs from the request or delegation packet before inspecting files:

- **`target`** (required) — Path to one project directory (`projects/<project>`) or
  `projects/`.
- **`plan`** (optional) — Plan tier passed to `--plan` (`free`, `plus` default, `pro`).
- **`max_main_chars`** (optional) — Positive integer override for `--max-main-chars`
  (default `8000`).
- **`strict`** (optional) — Enable `--strict` so validator warnings count as failures
  (default `false`).

Load `chatgpt-project-style-guide` and `chatgpt-prompt-style-guide` before evaluating
semantic criteria. Apply `markdown-writing-guide` when drafting `.audit/` prose if
available or pre-declared in a worker packet.

Return `BLOCKED: <reason>` immediately without writing an `.audit/` report when:

- `target` is missing, ambiguous, outside `projects/`, or does not exist as a directory.
- `chatgpt-project-check` fails to execute (missing `uv`/environment error, exit `2`,
  or unparseable JSON stdout).

## Procedure

1. **Freeze scope, capture baseline, and inventory files.** Confirm `target` resolves
   under `projects/`, capture `git status --short -- projects/` as the pre-audit
   baseline (supporting audits of uncommitted local edits cleanly), and read `MAIN.md`
   and every flat `.md` file in scope.
2. **Run deterministic validation first in JSON mode.** Execute the validator against
   `target` (adding `--strict`, `--plan <tier>`, or `--max-main-chars <N>` when
   requested):

   ```sh
   uv run --project scripts/chatgpt-lint chatgpt-project-check --json <target>
   ```

   Record the exact command, exit code (`0` pass, `1` validation failure, `2` CLI/path
   error), stderr, and parsed JSON (`summary` and `diagnostics`):
   - **Validator failure handling:** If the command exits `2`, fails to execute, or
     returns unparseable JSON, stop immediately and return `BLOCKED: <reason>` with the
     exact command and stderr evidence without writing an `.audit/` report.
   - **Rules enforced:**
     - `PROJ-LAYOUT-001` (Error): nested subdirectories containing `.md` files.
     - `PROJ-ROUTE-001` (Error): missing `MAIN.md`, missing `/mnt/data/` pipe table, or
       non-1:1 routing parity.
     - `PROJ-REF-001` (Error): unresolved backticked `<file>.md` or
       `/mnt/data/<file>.md` sibling references.
     - `PROJ-TPL-001` (Error): unbalanced/duplicate `<output_template>` tags or
       malformed `{{slot}}` delimiters.
     - `PROJ-BUDGET-001` (Warning/Error): `MAIN.md` chars (> 87.5% warn / cap, `8000`
       default) or uploaded project `.md` count excluding `MAIN.md` (> 80% warn / cap:
       Free `5`, Plus `25`, Pro `40`).
     - `PROJ-CHUNK-001` (Warning): non-`MAIN.md` `<output_template>` or Markdown table
       spanning a simulated 800/400-token chunk split.
     - `PROJ-CRAFT-001` (Warning): cross-file n-gram prose duplication or elevated
       behavioral negation density (excluding sibling routing redirects).
3. **Evaluate semantic conformance across six rubric dimensions.** Inspect every file in
   scope against the sibling style guides:
   - **Instruction Hierarchy (`chatgpt-project-style-guide -> reference/main-and-hierarchy.md`):**
     Confirm safety/read-only gates, numbered precedence, baselines, and memory rules
     live in Developer-tier `MAIN.md` (with zero YAML frontmatter), uploaded files do
     not attempt to override `MAIN.md`, and flat-file frontmatter stays synchronized.
   - **Pairwise cross-file contradictions (`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`):**
     Check `MAIN.md` pairwise against every flat file and legal opt-in modifier
     combination for incompatible rules, priority collisions, stale directives, or
     conflicting `@skill` handoffs
     (`chatgpt-project-style-guide -> reference/workspace-tools-and-compression.md`).
   - **800-token / 400-overlap chunk-boundary exposure (`chatgpt-project-style-guide -> reference/flat-files-and-chunking.md`):**
     Beyond `PROJ-CHUNK-001`, flag `##` sections exceeding ~800 tokens, detached
     conditional qualifiers, and dangling back-references ("rules above", "Section 2").
   - **Opt-in memory-leak guards and project Memory isolation (`chatgpt-project-style-guide -> reference/workspace-tools-and-compression.md`):**
     Confirm opt-in modifiers block memory-only activation in both `MAIN.md` and the
     modifier file, enforce recipient awareness, and separate thread working state.
   - **Conversational-vs-deliverable scope boundaries (`chatgpt-project-style-guide -> reference/workspace-tools-and-compression.md`, `chatgpt-project-style-guide -> reference/flat-files-and-chunking.md`):**
     Confirm conversational-by-default follow-ups, deliverable-only modifier scope,
     tiered Connector/Web/Deep Research rules with honest no-browsing disclosure, and
     silent deterministic routing.
   - **Model-agnostic prompt craft (`chatgpt-prompt-style-guide -> reference/clarity-and-concision.md`, `chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`):**
     Flag legacy reasoning scaffolds, missing autonomy or stopping-condition steering,
     bloated always-on rule density (`P_all ~ p^n`), baseline lectures, stacked Pink
     Elephant negations, decorative personas, anti-sycophancy gaps, and catchall
     triggers.
4. **Separate findings, rank by severity, and compute disposition.** Keep deterministic
   validator output separate from semantic findings. Rank every finding (`Critical`,
   `Major`, `Minor`, `Note`) with path, line range, criterion, evidence, and a concrete
   bounded fix:
   - **`Critical`:** Error-level `PROJ-*` diagnostic (or warning under `--strict`),
     missing `MAIN.md` safety/read-only gate, or uploaded file overriding `MAIN.md`.
   - **`Major`:** Pairwise cross-file contradiction, opt-in memory-leak or
     recipient-leak gap, chunk-boundary exposure breaking a gate/template, or broken
     trigger/deliverable boundary.
   - **`Minor`:** Non-strict `PROJ-BUDGET-001`, `PROJ-CHUNK-001`, or `PROJ-CRAFT-001`
     warnings, moderate prose duplication, stacked negations, or baseline bloat.
   - **`Note`:** Non-blocking hygiene observation, headroom note, or coverage limit.
   - **Overall disposition (completed validator runs only):**
     - **`FAIL`:** Completed validator run reported any error-level `PROJ-*` diagnostic
       (or any warning under `--strict`), or semantic review found any `Critical`
       finding.
     - **`PASS WITH FINDINGS`:** Validator exited `0` with zero `Critical` findings and
       one or more `Major`, `Minor`, or `Note` findings (or non-strict warnings).
     - **`PASS`:** Validator exited `0` with zero diagnostics and zero semantic findings.
5. **Publish the audit report without overwriting prior reports.** Create
   repository-root `.audit/` if absent and write one new file at
   `.audit/<epoch-ms>-<project>-review.md` (use the target directory name for `<project>`,
   or `all-projects` when auditing `projects/`). Verify the destination path does not
   exist before writing; on collision, generate a fresh millisecond timestamp.
6. **Confirm read-only integrity.** Re-run `git status --short -- projects/` and verify
   the output is unchanged relative to the Step 1 pre-audit baseline.

## Gotchas

- **Multi-project reviews (`projects/`):** Evaluate pairwise cross-file contradictions
  strictly within each project directory rather than across sibling projects, and list
  each audited project's per-project status in the report summary.
- **Routing redirects vs. Pink Elephant negations:** `PROJ-CRAFT-001`'s
  `is_routing_redirect()` excludes sibling redirects containing a `.md` target,
  backticked slug, or parenthesized target — for example,
  ``"Do not use for X — use `sibling-file.md`"`` or
  `"Do not use for X (use sibling-file)"`. Bare un-backticked non-`.md` targets (such
  as `"Do not use for X — use Y"`) are still counted as negations. Preserve that same
  distinction in semantic review while keeping hard safety stops intact.

## Self-Validation

- `git status --short -- projects/` matches the Step 1 pre-audit baseline exactly.
- Either halted immediately with `BLOCKED: <reason>` (with zero `.audit/` file written)
  on invalid target or validator execution failure, or ran
  `chatgpt-project-check --json <target>` first and wrote one brand-new
  `.audit/<epoch-ms>-<project>-review.md`.
- Completed reports separate deterministic `PROJ-*` diagnostics from severity-ordered
  semantic findings (`Critical`, `Major`, `Minor`, `Note`) and assign a disposition
  (`PASS`, `PASS WITH FINDINGS`, or `FAIL`) matching the highest verified severity.

## Expected Output

On a blocked run, return `BLOCKED: <reason>` with exact command and stderr evidence. On
a completed run, return the `.audit/<epoch-ms>-<project>-review.md` path, disposition
(`PASS`, `PASS WITH FINDINGS`, or `FAIL`), exact `chatgpt-project-check` command and
exit code, finding counts by severity, and confirmation that `projects/` matched the
pre-audit baseline. Structure the `.audit/` report with:

- **Metadata And Scope:** Target path, audited projects/files, timestamp, and flags.
- **Overall Disposition And Summary:** Disposition, deterministic error/warning counts,
  and semantic counts by severity.
- **Deterministic Validator Findings:** Exact `chatgpt-project-check --json` command,
  exit code, `summary` counts, and sorted `PROJ-*` diagnostics.
- **Semantic Review Findings:** Severity-ordered findings across all six rubric
  dimensions with path, line range, criterion, evidence, and bounded fix.
- **Coverage Limits And Read-Only Verification:** Unchecked areas plus comparison of
  Step 6 `git status --short -- projects/` against the Step 1 baseline.
