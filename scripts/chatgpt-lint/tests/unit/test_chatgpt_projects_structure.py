from __future__ import annotations

import ast
from collections import defaultdict
from pathlib import Path
from typing import TYPE_CHECKING

import pytest

from lib.chatgpt_projects import (
    PLAN_FILE_CAPS,
    RULE_LAYOUT,
    RULE_REF,
    RULE_ROUTE,
    RULE_TPL,
    PlanTier,
    ProjectCheckConfig,
    ProjectDiscoveryError,
    discover_project_dirs,
    format_display_path,
    validate_project,
    validate_projects,
)
from lib.shared import Severity

if TYPE_CHECKING:
    from lib.shared import Diagnostic

pytestmark = pytest.mark.unit


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _minimal_main(rows: list[tuple[str, str]], *, include_mnt_note: bool = True) -> str:
    header_note = (
        "Load only the needed project file (`/mnt/data/<skill>.md`).\n\n"
        if include_mnt_note
        else "Load only the needed project file.\n\n"
    )
    table_lines = [
        "| Skill | File | Use When |",
        "| :--- | :--- | :--- |",
        *[f"| `{name}` | `{filename}` | Handle {name}. |" for name, filename in rows],
    ]
    return "# Demo Project\n\n" + header_note + "\n".join(table_lines) + "\n"


def test_chatgpt_projects_package_contains_zero_click_imports() -> None:
    pkg_dir = Path(__file__).resolve().parents[2] / "src" / "lib" / "chatgpt_projects"
    py_files = sorted(pkg_dir.glob("*.py"))
    assert py_files

    for py_file in py_files:
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    assert alias.name != "click"
                    assert not alias.name.startswith("click.")
            elif isinstance(node, ast.ImportFrom) and node.module is not None:
                assert node.module != "click"
                assert not node.module.startswith("click.")


def test_plan_tiers_and_config_validation() -> None:
    assert PLAN_FILE_CAPS[PlanTier.FREE] == 5
    assert PLAN_FILE_CAPS[PlanTier.PLUS] == 25
    assert PLAN_FILE_CAPS[PlanTier.PRO] == 40

    default_cfg = ProjectCheckConfig()
    assert default_cfg.plan is PlanTier.PLUS
    assert default_cfg.max_main_chars == 8000

    with pytest.raises(ValueError, match="max_main_chars"):
        ProjectCheckConfig(max_main_chars=0)
    with pytest.raises(ValueError, match="chunk_size"):
        ProjectCheckConfig(chunk_size=0)
    with pytest.raises(ValueError, match="chunk_overlap"):
        ProjectCheckConfig(chunk_size=100, chunk_overlap=-1)
    with pytest.raises(ValueError, match="chunk_overlap"):
        ProjectCheckConfig(chunk_size=100, chunk_overlap=100)
    with pytest.raises(ValueError, match="ngram_size"):
        ProjectCheckConfig(ngram_size=0)
    with pytest.raises(ValueError, match="max_negation_density"):
        ProjectCheckConfig(max_negation_density=0.0)
    with pytest.raises(ValueError, match="min_negation_count"):
        ProjectCheckConfig(min_negation_count=0)


def test_discover_project_dirs_handles_single_parent_empty_and_invalid(
    tmp_path: Path,
) -> None:
    missing = tmp_path / "does-not-exist"
    with pytest.raises(ProjectDiscoveryError, match="does not exist"):
        discover_project_dirs(missing)

    regular_file = _write(tmp_path / "notes.md", "# Notes\n")
    with pytest.raises(ProjectDiscoveryError, match="not a directory"):
        discover_project_dirs(regular_file)

    single = tmp_path / "single"
    _write(single / "MAIN.md", "# Single\n")
    assert discover_project_dirs(single) == [single]

    parent = tmp_path / "projects"
    proj_b = parent / "beta"
    proj_a = parent / "alpha"
    hidden = parent / ".hidden"
    proj_b.mkdir(parents=True)
    proj_a.mkdir(parents=True)
    hidden.mkdir(parents=True)
    assert discover_project_dirs(parent) == [proj_a, proj_b]

    empty = tmp_path / "empty"
    empty.mkdir()
    assert discover_project_dirs(empty) == [empty]


def test_format_display_path_handles_none_relative_same_and_outside(
    tmp_path: Path,
) -> None:
    nested = tmp_path / "alpha" / "MAIN.md"
    outside = tmp_path.parent / "elsewhere.md"

    assert format_display_path(nested, None) == nested.as_posix()
    assert format_display_path(nested, tmp_path) == "alpha/MAIN.md"
    assert format_display_path(tmp_path, tmp_path) == "."
    assert format_display_path(outside, tmp_path) == outside.as_posix()


def test_proj_layout_001_rejects_nested_markdown_files(tmp_path: Path) -> None:
    proj = tmp_path / "demo"
    _write(proj / "MAIN.md", _minimal_main([("alpha", "alpha.md")]))
    _write(proj / "alpha.md", "# Alpha\n\nFollow `MAIN.md` rules.\n")
    _write(proj / "nested" / "deep.md", "# Deep\n")
    _write(proj / "nested" / "sub" / "deeper.md", "# Deeper\n")

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    layout_diags = [d for d in diags if d.rule == RULE_LAYOUT]

    assert [(d.path, d.line, d.severity) for d in layout_diags] == [
        ("demo/nested/deep.md", None, Severity.ERROR),
        ("demo/nested/sub/deeper.md", None, Severity.ERROR),
    ]


def test_proj_route_001_valid_patterns_and_main_only_project(tmp_path: Path) -> None:
    proj_a = tmp_path / "proj-a"
    _write(proj_a / "MAIN.md", _minimal_main([("alpha", "alpha.md")]))
    _write(proj_a / "alpha.md", "# Alpha\n\nRun clean analysis.\n")

    diags_a = validate_project(
        proj_a,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    assert [d for d in diags_a if d.rule == RULE_ROUTE] == []

    # Direct /mnt/data/ paths inside a 2-column table without a "File" header.
    proj_b = tmp_path / "proj-b"
    _write(
        proj_b / "MAIN.md",
        "# Project B\n\n"
        "| Target | Purpose |\n"
        "| :--- | :--- |\n"
        "| `/mnt/data/beta.md` | Execute beta workflow. |\n",
    )
    _write(proj_b / "beta.md", "# Beta\n\nExecute beta workflow steps.\n")
    diags_b = validate_project(
        proj_b,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    assert [d for d in diags_b if d.rule == RULE_ROUTE] == []

    # MAIN.md-only project with zero sibling files.
    proj_c = tmp_path / "proj-c"
    _write(proj_c / "MAIN.md", "# Standalone Project\n\nDirect instructions only.\n")
    diags_c = validate_project(
        proj_c,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    assert [d for d in diags_c if d.rule == RULE_ROUTE] == []


def test_proj_route_001_reports_all_routing_violations(tmp_path: Path) -> None:
    # 1. Missing MAIN.md
    no_main = tmp_path / "no-main"
    _write(no_main / "orphan.md", "# Orphan\n")
    diags = validate_project(
        no_main,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    route_diags = [d for d in diags if d.rule == RULE_ROUTE]
    assert len(route_diags) == 1
    assert route_diags[0].path == "no-main/MAIN.md"
    assert route_diags[0].severity is Severity.ERROR
    assert "Missing required MAIN.md" in route_diags[0].message

    # 2. MAIN.md without routing table while sibling exists
    no_table = tmp_path / "no-table"
    _write(no_table / "MAIN.md", "# Demo\n\nNo table here.\n")
    _write(no_table / "alpha.md", "# Alpha\n")
    route_diags = [
        d
        for d in validate_project(
            no_table,
            config=ProjectCheckConfig(force_token_fallback=True),
            display_root=tmp_path,
        )
        if d.rule == RULE_ROUTE
    ]
    assert len(route_diags) == 1
    assert "Markdown routing table" in route_diags[0].message

    # 3. Routing table exists, /mnt/data/ only appears inside code fence -> error
    no_mnt = tmp_path / "no-mnt"
    _write(
        no_mnt / "MAIN.md",
        _minimal_main([("alpha", "alpha.md")], include_mnt_note=False)
        + "\n```text\n/mnt/data/alpha.md\n```\n",
    )
    _write(no_mnt / "alpha.md", "# Alpha\n")
    route_diags = [
        d
        for d in validate_project(
            no_mnt,
            config=ProjectCheckConfig(force_token_fallback=True),
            display_root=tmp_path,
        )
        if d.rule == RULE_ROUTE
    ]
    assert len(route_diags) == 1
    assert "/mnt/data/" in route_diags[0].message

    # 4. Duplicate route, missing routed target, and unrouted sibling
    mismatch = tmp_path / "mismatch"
    _write(
        mismatch / "MAIN.md",
        _minimal_main(
            [
                ("alpha", "alpha.md"),
                ("alpha-dup", "alpha.md"),
                ("ghost", "/mnt/data/ghost.md"),
            ]
        ),
    )
    _write(mismatch / "alpha.md", "# Alpha\n")
    _write(mismatch / "unrouted.md", "# Unrouted\n")
    route_diags = [
        d
        for d in validate_project(
            mismatch,
            config=ProjectCheckConfig(force_token_fallback=True),
            display_root=tmp_path,
        )
        if d.rule == RULE_ROUTE
    ]
    messages = [d.message for d in route_diags]
    assert any("unrouted.md" in msg for msg in messages)
    assert any(
        "Duplicate routing table entry for 'alpha.md'" in msg for msg in messages
    )
    assert any("missing sibling file '/mnt/data/ghost.md'" in msg for msg in messages)


def test_proj_ref_001_validates_sibling_refs_and_ignores_urls_fences_placeholders(
    tmp_path: Path,
) -> None:
    proj = tmp_path / "refs"
    _write(
        proj / "MAIN.md",
        _minimal_main([("alpha", "alpha.md"), ("beta", "beta.md")]),
    )
    _write(
        proj / "alpha.md",
        "# Alpha\n\n"
        "See `MAIN.md`, `beta.md`, and `/mnt/data/beta.md`.\n"
        "Placeholder `/mnt/data/<file>.md` and URL `https://example.com/guide.md`.\n"
        "```markdown\n"
        "Inside fence: `fenced-missing.md`\n"
        "```\n"
        "Broken bare `missing.md`.\n"
        "Broken mnt `/mnt/data/also-missing.md`.\n"
        "Broken nested `sub/beta.md`.\n",
    )
    _write(proj / "beta.md", "# Beta\n\nValid helper.\n")

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    ref_diags = [d for d in diags if d.rule == RULE_REF]

    assert [(d.path, d.line, d.severity) for d in ref_diags] == [
        ("refs/alpha.md", 8, Severity.ERROR),
        ("refs/alpha.md", 9, Severity.ERROR),
        ("refs/alpha.md", 10, Severity.ERROR),
    ]
    assert "missing.md" in ref_diags[0].message
    assert "/mnt/data/also-missing.md" in ref_diags[1].message
    assert "sub/beta.md" in ref_diags[2].message


def test_proj_tpl_001_validates_output_template_tags_and_double_brace_slots(
    tmp_path: Path,
) -> None:
    valid_proj = tmp_path / "valid-tpl"
    _write(valid_proj / "MAIN.md", _minimal_main([("wf", "wf.md")]))
    _write(
        valid_proj / "wf.md",
        "# Workflow\n\n"
        "Emit `<output_template>` verbatim.\n\n"
        "<output_template>\n"
        "# {{Title}}\n"
        "- {{Item}}\n"
        "</output_template>\n",
    )
    valid_diags = [
        d
        for d in validate_project(
            valid_proj,
            config=ProjectCheckConfig(force_token_fallback=True),
            display_root=tmp_path,
        )
        if d.rule == RULE_TPL
    ]
    assert valid_diags == []

    bad_proj = tmp_path / "bad-tpl"
    _write(
        bad_proj / "MAIN.md",
        _minimal_main(
            [
                ("unclosed", "unclosed.md"),
                ("unopened", "unopened.md"),
                ("multi", "multi.md"),
                ("slots", "slots.md"),
            ]
        ),
    )
    _write(bad_proj / "unclosed.md", "# A\n\n<output_template>\nBody\n")
    _write(bad_proj / "unopened.md", "# B\n\n</output_template>\n")
    _write(
        bad_proj / "multi.md",
        "# C\n\n"
        "<output_template>\nFirst\n</output_template>\n"
        "<output_template>\nSecond\n</output_template>\n",
    )
    _write(
        bad_proj / "slots.md",
        "# D\n\n"
        "<output_template>\n"
        "Bad close }}\n"
        "Empty {{}}\n"
        "Unclosed {{missing\n"
        "</output_template>\n",
    )

    tpl_diags = [
        d
        for d in validate_project(
            bad_proj,
            config=ProjectCheckConfig(force_token_fallback=True),
            display_root=tmp_path,
        )
        if d.rule == RULE_TPL
    ]
    by_file: dict[str, list[Diagnostic]] = defaultdict(list)
    for diag in tpl_diags:
        by_file[diag.path].append(diag)

    assert len(by_file["bad-tpl/unclosed.md"]) == 1
    assert "Unclosed or nested" in by_file["bad-tpl/unclosed.md"][0].message
    assert len(by_file["bad-tpl/unopened.md"]) == 1
    assert "Unmatched closing" in by_file["bad-tpl/unopened.md"][0].message
    assert len(by_file["bad-tpl/multi.md"]) == 1
    assert "Multiple <output_template>" in by_file["bad-tpl/multi.md"][0].message
    assert len(by_file["bad-tpl/slots.md"]) == 3


def test_validate_projects_handles_single_and_parent_directories(
    tmp_path: Path,
) -> None:
    root = tmp_path / "projects"
    _write(root / "one" / "MAIN.md", _minimal_main([("a", "a.md")]))
    _write(root / "one" / "a.md", "# A\n\nUnique workflow alpha content.\n")
    _write(root / "two" / "MAIN.md", _minimal_main([("b", "b.md")]))
    _write(root / "two" / "b.md", "# B\n\nDifferent workflow beta content.\n")

    cfg = ProjectCheckConfig(force_token_fallback=True)
    assert validate_projects(root, config=cfg) == []
    assert validate_projects(root / "one", config=cfg) == []

    # Empty parent named 'projects' (with optional .gitkeep) discovers 0 projects.
    empty_projects = tmp_path / "empty-parent" / "projects"
    _write(empty_projects / ".gitkeep", "")
    assert validate_projects(empty_projects, config=cfg) == []


def test_proj_route_001_ignores_informational_tables_and_main_mentions(
    tmp_path: Path,
) -> None:
    proj = tmp_path / "multi-table"
    _write(
        proj / "MAIN.md",
        "# Multi-Table\n\n"
        "Files live under `/mnt/data/<file>.md`.\n\n"
        "| Mode | Guidance |\n"
        "| --- | --- |\n"
        "| Quick | Answer directly from MAIN.md without loading step.md. |\n\n"
        "| Skill | File | Use When |\n"
        "| --- | --- | --- |\n"
        "| `base` | `MAIN.md` | Always loaded. |\n"
        "| `step` | `step.md` | Execute step. |\n",
    )
    _write(proj / "step.md", "# Step\n\nUnique workflow guidance.\n")

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    assert [d for d in diags if d.rule == RULE_ROUTE] == []


def test_validate_project_handles_non_utf8_markdown(tmp_path: Path) -> None:
    proj = tmp_path / "bad-utf8"
    _write(proj / "MAIN.md", _minimal_main([("broken.md", "broken.md")]))
    (proj / "broken.md").write_bytes(b"\xff\xfe\x00not-utf8")

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    layout_diags = [d for d in diags if d.rule == RULE_LAYOUT]
    assert len(layout_diags) == 1
    assert layout_diags[0].path == "bad-utf8/broken.md"
    assert "not valid UTF-8" in layout_diags[0].message
