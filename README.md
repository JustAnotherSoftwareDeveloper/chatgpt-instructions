# chatgpt-instructions

A library of 8 portable Global ChatGPT Skills (`skills/`) and 3 domain-specific ChatGPT Projects (`projects/`), backed by local Python validation and `.zip` packaging tools (`scripts/chatgpt-lint/`).

Each Global Skill encodes an established analytical or operational methodology into a compact `SKILL.md` with on-demand reference files. Each ChatGPT Project pairs always-on `MAIN.md` instructions with flat workflow files for a single recurring domain.

## Global ChatGPT Skills

All 8 skills follow the `agentskills.io` bundle format, work independently without cross-skill dependencies, and use mutually exclusive trigger boundaries so they can be installed together in one ChatGPT account.

| Skill | Invoke | Focus |
| --- | --- | --- |
| [Deep Dive Research](skills/deep-dive-research/) | `@deep-dive-research` | Multi-source investigation, primary-source verification, independent corroboration, and historical baselining |
| [Critical Analysis](skills/critical-analysis/) | `@critical-analysis` | Hypothesis testing, causal and systemic mechanisms, competing explanations, and conditional forecasting |
| [Discovery & Evaluation](skills/discovery-and-evaluation/) | `@discovery-and-evaluation` | Option-space mapping, candidate discovery, eligibility vetting, tier analysis, and tradeoff comparisons |
| [Decision Making](skills/decision-making/) | `@decision-making` | Consequential choices under uncertainty using PrOACT, Value-Focused Thinking, MCDA, VOI, and DMDU/RDM |
| [Planning & Strategy](skills/planning-and-strategy/) | `@planning-and-strategy` | Rumelt's Strategy Kernel, Theory of Change, resource-aware roadmaps, WIP/capacity control, and assumption-based adaptation |
| [Diagnosis & Troubleshooting](skills/diagnosis-and-troubleshooting/) | `@diagnosis-and-troubleshooting` | Active fault isolation and fix verification using 8D lifecycle governance, Kepner-Tregoe Problem Analysis, and SRE practices |
| [Audit & Review](skills/audit-and-review/) | `@audit-and-review` | Evidence-driven QA audits, source/requirements verification, model and data checks, and regression reviews (ISO/IEC 20246, IIA/GAO, AQuA Book) |
| [Retrospective](skills/retrospective/) | `@retrospective` | Longitudinal reconstruction across historical chats and records, forecast calibration, and blameless postmortems |

Every skill enables narrow implicit activation (`allow_implicit_invocation: true`) alongside explicit `@<name>` invocation, and defers to specialized ChatGPT Project instructions when active inside a Project.

## ChatGPT Projects

Projects are flat workspaces containing one `MAIN.md` (pasted into ChatGPT Project Instructions) plus flat `.md` workflow and reference files (uploaded as Project Files):

- **[Recipes](projects/recipes/MAIN.md)** (`10` files) — Technique-first culinary research, recipe development, nutrition calculation, meal prep, troubleshooting, and recipe audits. Edit `MAIN.md` defaults for your own kitchen gear and dietary preferences.
- **[Shopping](projects/shopping/MAIN.md)** (`9` files) — Independent physical-goods buying research covering product discovery, price-tier mapping, seller evaluation, quick checks, and purchase audits. Defaults to USD and US shipping.
- **[Fantasy Football](projects/fantasy-football/MAIN.md)** (`5` files) — Lineup selection, start/sit decisions, waivers/streaming, and post-week reviews customized for a specific 12-team Full PPR ESPN league (edit the league baseline in `MAIN.md` before reusing).

## Using In ChatGPT

### Install Global Skills

Requires Python 3.11+ and [`uv`](https://docs.astral.sh/uv/). Build validated `.zip` archives into the gitignored `dist/` directory, then upload the `.zip` files you want in ChatGPT's Skills settings:

```sh
# Validate (--strict) and package all 8 skills into dist/<name>.zip
make zip

# Package a single skill
make zip SKILL=audit-and-review
```

Each archive contains a single `<name>/` root directory with junk and hidden files excluded, and fails before writing if strict validation reports any error or warning.

### Set Up A ChatGPT Project

1. Create a new Project in ChatGPT.
2. Copy the contents of `projects/<project>/MAIN.md` into the Project's **Instructions** field.
3. Upload the remaining `.md` files in `projects/<project>/` to the Project's **Files** section.

## Local Validation And Testing

Run checks from the repository root:

```sh
make check          # Validate all projects and skills (--strict)
make test           # Run the scripts/chatgpt-lint pytest suite
make clean          # Remove dist/
```

For targeted runs or JSON output, invoke the CLIs directly with `--project scripts/chatgpt-lint`:

```sh
uv run --project scripts/chatgpt-lint chatgpt-project-check projects/recipes --json
uv run --project scripts/chatgpt-lint chatgpt-project-check projects/shopping --plan plus
uv run --project scripts/chatgpt-lint chatgpt-skill-check --strict --json skills/audit-and-review
uv run --project scripts/chatgpt-lint chatgpt-skill-zip skills/audit-and-review -o dist --strict --json
```

Run `make help` to list all Makefile targets.

## Repository Layout

```text
chatgpt-instructions/
├── skills/                   # 8 portable Global ChatGPT Skill bundles (skills/<name>/)
├── projects/                 # 3 ChatGPT Projects (MAIN.md + flat .md Project Files)
├── scripts/chatgpt-lint/     # Python 3.11+ validation and .zip packaging CLIs + tests
├── .agents/skills/           # Project-local OpenCode & Antigravity authoring skills
├── .github/                  # Coding-agent repository routing instructions
├── Makefile                  # Shortcuts for make check, make test, make zip, make clean
└── LICENSE                   # GPL-3.0
```

Contributors using OpenCode or Antigravity can see [`.github/copilot-instructions.md`](.github/copilot-instructions.md) for the three-zone authoring map and the 11 project-local coding-agent skills under [`.agents/skills/`](.agents/skills/).

## Scope And Limits

- **Manual upload only:** `make zip` produces local `.zip` bundles under gitignored `dist/` for manual upload to ChatGPT; this repository does not include ChatGPT upload APIs, sync manifests, or browser automation.
- **Deterministic checks, not LLM evals:** `chatgpt-project-check` and `chatgpt-skill-check` enforce structure, frontmatter schema, line/character/token budgets, heading chunking, link integrity, and static security rules rather than grading model transcripts.
- **Python-only skill scripts:** None of the current 8 skills require bundled scripts; any future scripted skill uses Python 3.11+ under `skills/<name>/scripts/` with unit tests isolated outside the bundle under `tests/skills/<name>/`.

## License

Licensed under the [GNU General Public License v3.0](LICENSE).
