# chatgpt-instructions

Authoring, local validation, and `.zip` packaging repository for ChatGPT Projects (`projects/`) and portable Global ChatGPT Skills (`skills/`). Includes deterministic Python CLIs and two project-local coding-agent skill families discovered automatically by OpenCode and Antigravity.

## Repository Layout

```text
chatgpt-instructions/
├── projects/                 # ChatGPT Projects: always-on MAIN.md + flat .md sources
│   ├── fantasy-football/
│   ├── recipes/
│   └── shopping/
├── skills/                   # Global ChatGPT Skills (skills/<name>/)
├── tests/skills/             # External pytest suites (created per scripted skill: tests/skills/<name>/)
├── .agents/skills/           # OpenCode & Antigravity coding-agent skills (11 skills)
├── scripts/chatgpt-lint/     # Python 3.11+ validation/packaging CLIs and test suite
├── Makefile                  # Shortcuts for validation, testing, and skill zipping
├── dist/                     # Gitignored .zip output directory for skill uploads
└── LICENSE
```

- **`projects/<project>/` (ChatGPT Projects):** Flat workspace containers pairing always-on `MAIN.md` instructions with flat `.md` sources.
- **`skills/<name>/` and `tests/skills/<name>/` (Global ChatGPT Skills):** Portable `agentskills.io` bundles (`SKILL.md`, optional `agents/openai.yaml`, `references/`, Python-only `scripts/*.py`, `assets/`), with unit tests isolated outside each bundle under `tests/skills/<name>/`.
- **`.agents/skills/<name>/` (Coding-Agent Skills):** Project-local skills for OpenCode and Antigravity governing how Projects and Global Skills are planned, authored, and audited.
- **`scripts/chatgpt-lint/` (Validator & Packaging CLIs):** Python package providing `chatgpt-project-check`, `chatgpt-skill-check`, and `chatgpt-skill-zip`.

## Local Validation

Requires Python 3.11+ and `uv`. Run validator commands from the repository root using `--project scripts/chatgpt-lint` so relative `projects/` and `skills/` paths resolve from the repo root:

```sh
# Validate all ChatGPT Projects
uv run --project scripts/chatgpt-lint chatgpt-project-check projects/

# Validate one ChatGPT Project with JSON output or an explicit plan tier
uv run --project scripts/chatgpt-lint chatgpt-project-check projects/recipes --json
uv run --project scripts/chatgpt-lint chatgpt-project-check projects/shopping --plan plus

# Inspect Global ChatGPT Skill validator options (or validate a bundle under skills/<name>/)
uv run --project scripts/chatgpt-lint chatgpt-skill-check --help
```

Once a Global ChatGPT Skill exists under `skills/<name>/`, validate it (and run any external script tests under `tests/skills/<name>/`) with:

```sh
uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>
uv run --project scripts/chatgpt-lint pytest tests/skills/<name> -q
```

Run the validator and packager package unit and integration tests:

```sh
uv run --directory scripts/chatgpt-lint pytest -q
```

All CLIs exit `0` when clean (or warnings-only without `--strict`), `1` on validation errors (or warnings with `--strict`), and `2` on invalid input paths, packaging constraint failures, or invalid options.

## Packaging Skills For Upload

Build deterministic `.zip` archives (single `<name>/` root folder, junk/hidden files excluded, validated before writing) into the gitignored `dist/` directory:

```sh
# Validate (--strict) and zip all skills into dist/<name>.zip
make zip

# Validate (--strict) and zip a single skill
make zip SKILL=retrospective

# Remove dist/
make clean

# Direct CLI usage
uv run --project scripts/chatgpt-lint chatgpt-skill-zip skills/ --strict
uv run --project scripts/chatgpt-lint chatgpt-skill-zip skills/retrospective -o dist --json
```

Run `make help` to see all shortcuts (`make check`, `make test`, `make zip`, `make clean`).

## Coding-Agent Skill Families

OpenCode and Antigravity automatically discover the 11 project-local skills under [`.agents/skills/`](.agents/skills/) without extra configuration:

- **Family 1 — ChatGPT Projects (`projects/<project>/`):** `chatgpt-project-planning`, `chatgpt-project-writer`, `chatgpt-project-reviewer`, and `chatgpt-project-style-guide`.
- **Family 2 — Global ChatGPT Skills (`skills/<name>/` and `tests/skills/<name>/`):** `chatgpt-skill-planning`, `chatgpt-skill-writer`, `chatgpt-skill-script-writer`, `chatgpt-skill-reviewer`, `chatgpt-skill-style-guide`, and `chatgpt-skill-script-style-guide`.
- **Shared Prompt Craft:** `chatgpt-prompt-style-guide`, providing model-agnostic instruction craft consumed by both families.

## Scope Boundaries

- **No upload or sync automation:** Local `.zip` archives are built into gitignored `dist/` for manual upload to ChatGPT; this repository excludes upload/sync APIs, staging manifests, and browser automation.
- **No behavioral eval suites:** Local checks cover deterministic structure, schema, chunking, and static security rules rather than transcript grading.
- **Python-only Global Skill scripts:** Bundled scripts under `skills/<name>/scripts/` use Python 3.11+ only (no Bash, Node.js, or TypeScript), with unit tests kept outside the bundle under `tests/skills/<name>/`.

## License

Licensed under the [GNU General Public License v3.0](LICENSE).
