# Repository Instructions — `chatgpt-instructions`

Route every task in this repository to its owning zone, skill family, and local validator. Keep style rules in the `.agents/skills/chatgpt-*-style-guide/` skills rather than restating them here.

## Three-Zone Routing Map

1. **ChatGPT Projects — `projects/<project>/`**
   - **Contents:** Flat workspace containers with always-on `MAIN.md` Project Instructions and flat `.md` Project Sources.
   - **Planning:** `chatgpt-project-planning`
   - **Write owner:** `chatgpt-project-writer`
   - **Read-only review:** `chatgpt-project-reviewer`
   - **Style guides:** `chatgpt-project-style-guide`, `chatgpt-prompt-style-guide`
   - **Validation:** `uv run --project scripts/chatgpt-lint chatgpt-project-check projects/<project>` (or `projects/` for all projects)

2. **Global ChatGPT Skills — `skills/<name>/` and `tests/skills/<name>/`**
   - **Contents:** Portable `agentskills.io` bundles (`SKILL.md`, optional `agents/openai.yaml`, `references/`, Python-only `scripts/*.py`, `assets/`) with unit tests kept outside the bundle under `tests/skills/<name>/` (both directories created on demand per skill).
   - **Planning:** `chatgpt-skill-planning`
   - **Markdown and metadata write owner:** `chatgpt-skill-writer`
   - **Python script and external test write owner:** `chatgpt-skill-script-writer`
   - **Read-only review:** `chatgpt-skill-reviewer`
   - **Style guides:** `chatgpt-skill-style-guide`, `chatgpt-skill-script-style-guide`, `chatgpt-prompt-style-guide`
   - **Validation & tests:** `uv run --project scripts/chatgpt-lint chatgpt-skill-check skills/<name>` (or `skills/` for all skills), and `uv run --project scripts/chatgpt-lint pytest tests/skills/<name>` for external script tests

3. **Coding-Agent Skills — `.agents/skills/<name>/`**
   - **Contents:** Project-local OpenCode and Antigravity coding-agent skills discovered natively by both tools.
   - **Planning, authoring, and review:** `skill-architect`, `skill-factory`, `skill-reviewer`

## Validation & Packaging Package — `scripts/chatgpt-lint/`

- Python 3.11+ package exposing `chatgpt-project-check`, `chatgpt-skill-check`, and `chatgpt-skill-zip`, owned by `enterprise-python-writer`.
- Run the package test suite with `uv run --directory scripts/chatgpt-lint pytest -q` (or `make test`).
- Run `chatgpt-project-check`, `chatgpt-skill-check`, and `chatgpt-skill-zip` with `--project scripts/chatgpt-lint` from the repository root (or via `make check` / `make zip`) so relative `projects/`, `skills/`, and `dist/` paths resolve from the repo root.

## Scope Exclusions

- **No upload or sync automation:** Local `.zip` skill archives are generated into gitignored `dist/` for manual upload; keep remote upload APIs, staging manifests, and browser upload scripts out of this repository.
- **No eval suites:** Keep behavioral eval harnesses and transcript-grading workflows out of this repository.
- **Python-only Global Skill scripts:** Bundled scripts under `skills/<name>/scripts/` use Python 3.11+ only (no Bash, Node.js, or TypeScript), and unit tests live strictly under `tests/skills/<name>/`.
