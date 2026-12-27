# MAIN.md And Instruction Hierarchy

`MAIN.md` holds the always-on Project Instructions pasted into a ChatGPT Project. It
overrides account-wide Custom Instructions inside the project, sits above uploaded flat
files in privilege, and serves as the routing index for every uploaded `.md` file.

## Operational Character Envelope

Keep `MAIN.md` comfortably inside an **8,000-character** operational ceiling. OpenAI
does not publish an official hard SLA character limit for Project Instructions; 8,000
characters is a community-observed boundary verified in practice, so treat it as a
configurable safety envelope rather than a guaranteed API cap.

- **Validator bounds (`PROJ-BUDGET-001`):** `chatgpt-project-check` warns above
  **7,000 characters** (87.5% of the default limit) and fails above **8,000 characters**
  (adjustable via `--max-main-chars`).
- **Working headroom:** Target roughly **4,500 to 6,500 characters** for mature
  projects so routine bug fixes and new routing rows fit without hitting truncation or
  crowding always-on attention.
- **Keep always-on rule count lean:** Every rule added to `MAIN.md` is active on every
  turn and taxes compliance across all other rules. Apply the rule-compression and
  baseline-filtering principles in
  `chatgpt-prompt-style-guide -> reference/clarity-and-concision.md` before expanding
  `MAIN.md`.

## Instruction Hierarchy Placement

OpenAI's Instruction Hierarchy enforces four descending privilege tiers: System / Safety
Policies > Developer Instructions > User Instructions > Tool / External Data
Instructions. Inside a ChatGPT Project, `MAIN.md` operates at the **Developer / Project
tier**, while uploaded `/mnt/data/<file>.md` files enter through Code Interpreter or
File Search retrieval at the lower **Tool / External Data tier**.

Because uploaded files carry lower privilege than `MAIN.md` and interactive user turns,
place each rule at the exact tier that matches its authority:

- **Keep in `MAIN.md` (always-on, higher privilege):**
  - Non-negotiable safety, legal, compliance, and read-only action boundaries.
  - An explicit numbered precedence stack ordering safety, current user requirements,
    locked thread decisions, active opt-in modifiers, deliverable templates, and project
    defaults.
  - Verified project baselines that govern most turns (owned equipment, league scoring
    tables, currency/shipping defaults, timezones).
  - Conversational-by-default posture between formal deliverables and working-state /
    memory-isolation invariants.
  - The flat-file routing table mapping every uploaded `.md` file.
- **Move to flat uploaded `.md` files (loaded on demand, lower privilege):**
  - Task-specific workflow procedures and multi-section `<output_template>` blocks.
  - Deep research protocols, source-vetting rubrics, and domain evaluation catalogs.
  - Opt-in modifiers that reshape deliverables only when explicitly invoked.

Never rely on an uploaded `.md` file to override a conflicting rule in `MAIN.md`, and
never place a hard safety or memory-isolation gate solely inside an uploaded file.
Resolve any conflict between `MAIN.md` and a flat file directly in `MAIN.md` using the
zero-contradiction rules in
`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`.

## Routing Table Contract

ChatGPT Projects have no native skill-loader runtime for uploaded `.md` files.
`MAIN.md` acts as the Stage 1 discovery catalog through a routing table that points to
each flat file at `/mnt/data/<file>.md`.

- **Exact 1:1 parity (`PROJ-ROUTE-001`):** Every non-`MAIN.md` `.md` file in
  `projects/<project>/` must appear in the `MAIN.md` routing table, and every file
  named in the routing table must exist on disk in the same directory.
- **Explicit `/mnt/data/` convention:** State once in the routing section that all
  project files live as a flat set at `/mnt/data/<file>.md` (or `/mnt/data/<skill>.md`)
  so ChatGPT can read whole files directly via Code Interpreter when available.
- **Selective loading and silent routing:** Direct ChatGPT to load only the file(s)
  matching the request, answer directly from `MAIN.md` when no specialized file fits,
  and keep internal filenames and routing commentary out of normal user replies unless
  the user asks for an audit or evidentiary basis.
- **Role grouping and tie-breaking:** Group larger routing tables by file role (for
  example, `Workflow Skills`, `Supporting Skills (Load on Demand)`, and
  `Context & Modifier Skills (Opt-In Only)`). When multiple workflows could match a
  formal deliverable request, declare a deterministic first-match priority order in the
  routing lead-in while letting an explicit user deliverable request win.

Example (`MAIN.md` routing section; fenced to preserve `TABLE-001`):

```markdown
## 4. Skill Routing
All project files live as a flat file set (`/mnt/data/<skill>.md`). Load **only** the
file(s) matching the request; if none fit, answer directly from the rules above. Keep
internal filenames and routing mechanics out of normal replies. For formal deliverables,
pick one primary workflow using first-match priority (Audit > Compare > Draft); an
explicit user request always wins.

### Workflow Skills
| Skill | File | Use When |
| :--- | :--- | :--- |
| `audit-draft` | `audit-draft.md` | QA-checking a prior output for factual or structural defects. |
| `compare-options` | `compare-options.md` | Building a researched shortlist across multiple candidates. |
| `write-deliverable` | `write-deliverable.md` | Drafting a complete canonical deliverable from scratch or thread state. |

### Context & Modifier Skills (Opt-In Only)
| Skill | File | Use When |
| :--- | :--- | :--- |
| `strict-budget` | `strict-budget.md` | User explicitly invokes strict cost-ceiling constraints for the deliverable. |
```

## Sibling References And Frontmatter Metadata

Keep cross-file references and metadata synchronized whenever files are added, renamed,
split, or merged.

- **Sibling reference closure (`PROJ-REF-001`):** Every backticked `<file>.md`
  reference inside `MAIN.md` or any flat project file must resolve to an existing file
  in the same `projects/<project>/` directory. Refer to sibling files consistently by
  exact filename (for example, `` `research-recipes.md` ``) in prose and by stem in
  YAML `compatibility` lists.
- **No frontmatter on `MAIN.md`:** Begin `MAIN.md` directly with `# <Project Name> —
  Project Instructions`. `MAIN.md` is pasted into the ChatGPT Project Instructions UI
  box, where YAML frontmatter wastes characters and adds noise.
- **Portable frontmatter on flat `.md` files:** Begin every uploaded flat `.md` file
  with YAML frontmatter aligned with portable skill conventions:
  - `name`: lowercase alphanumeric with single hyphens, matching the `.md` filename
    stem exactly.
  - `description`: concise third-person trigger summary stating what the file produces,
    when to load it, and explicit negative redirects naming sibling files for near-miss
    requests (`chatgpt-prompt-style-guide -> reference/constraints-and-triggers.md`).
  - `compatibility`: short note listing sibling files it composes with or required
    workspace capabilities (such as live web search or a named MCP connector).
  - `metadata`: flat string-to-string map recording `version` (quoted string such as
    `"1.0"`, incremented on substantive behavioral edits) and `scope` (short role label
    such as `"full-recipe"` or `"workflow-modifier"`).

## Validator Gotchas

Keep three parser behaviors in mind so valid instructions do not trip
`chatgpt-project-check`:

- **`PROJ-REF-001` scans every backticked `*.md` span outside fenced code blocks:**
  Every backticked Markdown filename must resolve to a sibling file in the same
  `projects/<project>/` directory. Reference external Global ChatGPT Skills by bare
  `@skill-name` rather than backticking `` `SKILL.md` ``.
- **`PROJ-ROUTE-001` requires a live GFM pipe table plus `/mnt/data/`:** Routing
  parity inspects live GitHub Flavored Markdown pipe tables (not bullet lists) and
  requires `/mnt/data/` outside fenced code blocks.
- **`PROJ-TPL-001` scans inline code spans for `{{` and `}}`:** Keep double-brace
  delimiters balanced even inside inline code spans (for example, write `` `{{slot}}` ``
  rather than bare `` `{{` `` or `` `}}` ``).
