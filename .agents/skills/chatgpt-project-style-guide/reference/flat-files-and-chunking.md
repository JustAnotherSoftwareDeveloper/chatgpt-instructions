# Flat Files And Chunking

ChatGPT Projects accept individual flat `.md` files as Project Sources. Uploaded `.zip`
archives are not unpacked as searchable project sources and cause indexing or upload
failures, so every project file must stay flat, self-contained, and safe across both
whole-file reads and mechanical chunking.

## Flat Folder Layout And Plan File Caps

Keep every file in a ChatGPT Project directly inside `projects/<project>/` with zero
nested directories containing `.md` files.

- **Flat layout rule (`PROJ-LAYOUT-001`):** `chatgpt-project-check` rejects any nested
  subdirectory under `projects/<project>/` that contains `.md` files. Flat layout
  mirrors ChatGPT Projects' flat Project Sources upload list and keeps `/mnt/data/`
  paths unambiguous.
- **Plan file-count caps (`PROJ-BUDGET-001`):** `PROJ-BUDGET-001` counts uploaded
  project `.md` files excluding `MAIN.md` (which goes into Project Instructions):
  - **Free:** 5 files (historically observed; some summaries group Free with Plus at 25,
    so treat 5 as the conservative floor when targeting Free accounts).
  - **Go / Plus:** 25 files (default `--plan plus` validator tier).
  - **Pro / Business / Enterprise / Edu:** 40 files.
- **Headroom and consolidation:** `chatgpt-project-check` warns above **80%** of the
  selected plan cap and fails above the cap. Consolidate closely related reference
  sections into one Composable Domain Guide or Supporting file before approaching the
  plan limit; splitting into excessive micro-files also inflates the `MAIN.md` routing
  table.

## Four Flat-File Archetypes

Choose one clear archetype per uploaded `.md` file so triggers stay disjoint and
composition stays predictable.

- **Workflow file:** Owns one recurring formal deliverable or structured task (for
  example, full recipe emission, weekly lineup optimization, or product comparison).
  - Contains mandatory execution steps, deliverable-scoped constraints, and an
    `<output_template>` block when output structure is fragile.
  - Fires on formal deliverable requests or explicit user invocation; yields to
    conversational replies from `MAIN.md` during casual follow-up turns.
- **Supporting file (load on demand):** Supplies shared methodology, vetting rubrics,
  or evaluation lenses consumed by multiple workflow files and narrow targeted queries
  (for example, culinary research standards or pricing and seller verification).
  - Defines explicit depth tiers (such as full deep research vs. 2–4 source targeted
    validation) so narrow follow-ups stay fast without dropping rigor.
  - Centralizes shared rules once so workflow files cite the supporting file rather
    than duplicating its rubric.
- **Opt-In Modifier file:** Layers specialized constraints, companion auto-loads, or
  formatting overrides onto existing workflows only when explicitly requested (for
  example, batch meal-prep or personal dietary tolerances).
  - Declares three explicit boundaries: a strict opt-in trigger prohibiting activation
    from chat or project memory alone, clear thread stickiness (sticky until removed vs.
    single-request scope), and a deliverable-only boundary so intermediate conversational
    questions do not trigger full modifier boilerplate.
  - Specifies precedence against `MAIN.md` and other modifiers when combined.
- **Composable Domain Guide file:** Collects multi-domain reference guidance into one
  flat file using uniform, self-contained `##` sections (for example, domain-specific
  evaluation criteria, authoritative source types, practical considerations, and
  misleading marketing claims).
  - Operates as non-mandatory research assistance where multiple `##` sections combine
    simultaneously for hybrid subjects without duplicating generic workflow or vetting
    rules.

## Code Interpreter Reads Versus File Search Chunking

ChatGPT Projects retrieves uploaded `.md` files through two different runtime paths,
and OpenAI does not guarantee which path runs on every turn or plan tier. Author flat
files so they work reliably under both paths:

- **Python Code Interpreter (`/mnt/data/<file>.md`):** Mounts uploaded files whole on
  disk (ephemeral Linux container subject to session timeouts) for deterministic
  whole-file reads with zero chunking. Referencing exact `/mnt/data/<file>.md` paths in
  `MAIN.md` steers ChatGPT toward whole-file loading.
- **RAG File Search (mechanical chunking):** OpenAI's documented API File Search
  default (`auto`) slices Markdown files mechanically into **800-token chunks with
  400-token overlap** without respecting `#`/`##` headings or fenced code blocks.
  OpenAI does not publicly confirm whether consumer ChatGPT Projects uses identical
  chunk parameters on every release; treat 800-token / 400-overlap splitting as the
  conservative design baseline.

Apply four chunk-safe authoring habits to every flat file:

- **Keep `##` sections self-contained and compact:** Target well under ~800 tokens per
  section where practical, and keep qualifying conditions beside the rule they restrict
  so a partial retrieval never reads a conditional rule as unconditional.
- **Avoid dangling back-references:** Name the exact concept or rule instead of writing
  "follow the rules above" or "see Section 2" across distant sections that may land in
  separate chunks.
- **Keep `<output_template>` blocks and tables atomic (`PROJ-CHUNK-001`):**
  `chatgpt-project-check` simulates 800-token / 400-overlap mechanical chunking and
  warns whenever an `<output_template>` block or Markdown table spans a chunk boundary.
  Keep templates tight, trim redundant explanatory comments inside templates, and place
  the template cleanly in its own dedicated section rather than wedging it across
  unrelated prose.
- **Eliminate cross-file duplication (`PROJ-CRAFT-001`):** Duplicating paragraphs
  across `MAIN.md` and uploaded files wastes context, triggers redundant File Search
  hits, and invites drift. State each invariant once in its owning file and reference
  it briefly from siblings.

## Output Template And Slot Hygiene

When a workflow requires strict section order or exact fields, isolate the deliverable
contract inside `<output_template>` tags rather than mixing output headings with
internal execution rules.

- **Balanced tags and slots (`PROJ-TPL-001`):** Include zero or one balanced
  `<output_template>...</output_template>` pair per file, and balance every `{{slot}}`
  double-brace placeholder (no stray `{{` or `}}`).
- **Explicit separation of private rules:** State immediately before `<output_template>`
  that ChatGPT must replace every `{{slot}}` and keep operational instructions outside
  the tag out of the emitted reply.
- **Inline conditional comments:** Place inclusion rules directly above optional
  sections using concise HTML comments (for example, `<!-- INCLUDE ONLY WHEN ... -->`
  or `<!-- OMIT ENTIRELY IF NO EXTERNAL BROWSING OCCURRED -->`) so optional blocks stay
  cleanly scoped without bloating always-emitted output.
- **Positive constraint framing (`PROJ-CRAFT-001`):** Write workflow instructions and
  template comments as concrete positive actions rather than stacked negative
  prohibitions; reserve explicit negations for hard safety stops and sibling redirects
  in frontmatter descriptions
  (`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`).

Example (compact chunk-safe `<output_template>` contract):

```markdown
## Output Contract
Emit the structure inside `<output_template>`, replacing every `{{slot}}` and following
conditional comments. Keep operational instructions outside the tag out of the reply.

<output_template>
# {{Deliverable Title}}

## Summary
{{2-3 sentences stating the recommendation, decisive tradeoff, and scope fit.}}

## Action Plan
- **Primary path:** {{concrete action and verification cue}}
- **Fallback:** {{trigger condition and recovery step}}

<!-- OMIT ENTIRELY IF NO EXTERNAL BROWSING OCCURRED -->
## Sources
1. {{Source Name — URL — why used}}
</output_template>
```
