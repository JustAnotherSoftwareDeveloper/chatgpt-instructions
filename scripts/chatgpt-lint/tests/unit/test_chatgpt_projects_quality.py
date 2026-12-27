from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from lib.chatgpt_projects import (
    RULE_BUDGET,
    RULE_CHUNK,
    RULE_CRAFT,
    PlanTier,
    ProjectCheckConfig,
    validate_project,
)
from lib.shared import Severity
from tests.conftest import FakeTokenEncoder

if TYPE_CHECKING:
    from pathlib import Path

    from lib.shared import TokenEncoder

pytestmark = pytest.mark.unit


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _pad_main(base: str, target_len: int) -> str:
    assert len(base) <= target_len
    return base + ("x" * (target_len - len(base)))


def _routed_main(siblings: list[str]) -> str:
    rows = [
        f"| `{name.removesuffix('.md')}` | `{name}` | Route {idx}. |"
        for idx, name in enumerate(siblings, start=1)
    ]
    return (
        "# Project\n\n"
        "Flat files live under `/mnt/data/<file>.md`.\n\n"
        "| Skill | File | Use When |\n"
        "| :--- | :--- | :--- |\n" + "\n".join(rows) + "\n"
    )


@pytest.mark.parametrize(
    ("char_len", "max_chars", "expected_severity"),
    [
        pytest.param(875, 1000, None, id="at-87.5-percent-clean"),
        pytest.param(876, 1000, Severity.WARNING, id="above-87.5-percent-warns"),
        pytest.param(1000, 1000, Severity.WARNING, id="at-100-percent-warns"),
        pytest.param(1001, 1000, Severity.ERROR, id="above-100-percent-errors"),
    ],
)
def test_proj_budget_001_main_char_thresholds(
    tmp_path: Path,
    char_len: int,
    max_chars: int,
    expected_severity: Severity | None,
) -> None:
    proj = tmp_path / "budget-main"
    _write(proj / "MAIN.md", _pad_main("# Main\n\n", char_len))

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(max_main_chars=max_chars, force_token_fallback=True),
        display_root=tmp_path,
    )
    budget_diags = [d for d in diags if d.rule == RULE_BUDGET]

    if expected_severity is None:
        assert budget_diags == []
    else:
        assert len(budget_diags) == 1
        assert budget_diags[0].path == "budget-main/MAIN.md"
        assert budget_diags[0].severity is expected_severity


@pytest.mark.parametrize(
    ("plan", "uploaded_files", "expected_severity"),
    [
        pytest.param(PlanTier.FREE, 4, None, id="free-at-80-percent-ok"),
        pytest.param(PlanTier.FREE, 5, Severity.WARNING, id="free-above-80-warns"),
        pytest.param(PlanTier.FREE, 6, Severity.ERROR, id="free-above-cap-errors"),
        pytest.param(PlanTier.PLUS, 20, None, id="plus-at-80-percent-ok"),
        pytest.param(PlanTier.PLUS, 21, Severity.WARNING, id="plus-above-80-warns"),
        pytest.param(PlanTier.PLUS, 26, Severity.ERROR, id="plus-above-cap-errors"),
        pytest.param(PlanTier.PRO, 32, None, id="pro-at-80-percent-ok"),
        pytest.param(PlanTier.PRO, 33, Severity.WARNING, id="pro-above-80-warns"),
        pytest.param(PlanTier.PRO, 41, Severity.ERROR, id="pro-above-cap-errors"),
    ],
)
def test_proj_budget_001_plan_file_caps(
    tmp_path: Path,
    plan: PlanTier,
    uploaded_files: int,
    expected_severity: Severity | None,
) -> None:
    proj = tmp_path / f"plan-{plan.value}-{uploaded_files}"
    siblings = [f"s{idx:02d}.md" for idx in range(1, uploaded_files + 1)]
    _write(proj / "MAIN.md", _routed_main(siblings))
    for name in siblings:
        _write(proj / name, f"# {name}\n\nUnique section for {name}.\n")

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(
            plan=plan,
            max_main_chars=20_000,
            force_token_fallback=True,
        ),
        display_root=tmp_path,
    )
    budget_diags = [d for d in diags if d.rule == RULE_BUDGET]

    if expected_severity is None:
        assert budget_diags == []
    else:
        assert len(budget_diags) == 1
        assert budget_diags[0].path == proj.name
        assert budget_diags[0].severity is expected_severity


def test_proj_budget_001_handles_missing_main_md(tmp_path: Path) -> None:
    proj = tmp_path / "no-main-budget"
    for idx in range(6):
        _write(proj / f"f{idx}.md", f"# File {idx}\n")

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(plan=PlanTier.FREE, force_token_fallback=True),
        display_root=tmp_path,
    )
    budget_diags = [d for d in diags if d.rule == RULE_BUDGET]
    assert len(budget_diags) == 1
    assert budget_diags[0].severity is Severity.ERROR


def test_proj_chunk_001_detects_split_templates_and_tables(tmp_path: Path) -> None:
    # Single-chunk file: neither template nor table crosses any split.
    small_proj = tmp_path / "chunk-small"
    _write(small_proj / "MAIN.md", _routed_main(["small.md"]))
    _write(
        small_proj / "small.md",
        "# Small\n\n"
        "| Col | Val |\n"
        "| --- | --- |\n"
        "| a | b |\n\n"
        "<output_template>\n"
        "# {{Title}}\n"
        "</output_template>\n",
    )
    small_diags = [
        d
        for d in validate_project(
            small_proj,
            config=ProjectCheckConfig(
                chunk_size=100,
                chunk_overlap=50,
                encoder_loader=lambda _enc: FakeTokenEncoder(),
            ),
            display_root=tmp_path,
        )
        if d.rule == RULE_CHUNK
    ]
    assert small_diags == []

    # Multi-chunk file where early block stays completely inside chunk 0.
    safe_multi = tmp_path / "chunk-safe-multi"
    _write(safe_multi / "MAIN.md", _routed_main(["safe.md"]))
    filler = "\n".join(f"alpha{i} beta{i} gamma{i} delta{i}" for i in range(15))
    _write(
        safe_multi / "safe.md",
        "<output_template>\n"
        "short template\n"
        "</output_template>\n"
        "| A | B |\n"
        "| - | - |\n"
        "| x | y |\n" + filler + "\n",
    )
    safe_diags = [
        d
        for d in validate_project(
            safe_multi,
            config=ProjectCheckConfig(
                chunk_size=20,
                chunk_overlap=10,
                encoder_loader=lambda _enc: FakeTokenEncoder(),
            ),
            display_root=tmp_path,
        )
        if d.rule == RULE_CHUNK
    ]
    assert safe_diags == []

    # Multi-chunk file with:
    # 1. A small Markdown table straddling chunk 0's end boundary (wholly
    #    contained in overlapping chunk 1 -> NOT flagged).
    # 2. A large Markdown table longer than a single chunk (not wholly contained
    #    in any single chunk -> flagged).
    # 3. An <output_template> longer than a single chunk (not wholly contained
    #    in any single chunk -> flagged).
    split_proj = tmp_path / "chunk-split"
    _write(split_proj / "MAIN.md", _routed_main(["split.md"]))
    lines = [
        "w1 w2 w3 w4 w5",  # 5 tokens (total 5)
        "w6 w7 w8 w9 w10",  # 5 tokens (total 10)
        "w11 w12 w13 w14 w15",  # 5 tokens (total 15)
        "| Head | Value |",  # 5 tokens (total 20; overlap chunk keeps lines 4-6 intact)
        "| --- | --- |",  # 5 tokens (total 25)
        "| one | two |",  # 5 tokens (total 30)
        "",
        "| BigA | BigB | BigC |",
        "| --- | --- | --- |",
        *[f"| r{i}a | r{i}b | r{i}c |" for i in range(6)],
        "",
        "<output_template>",
        *[f"t{i} u{i} v{i} w{i} x{i}" for i in range(6)],
        "</output_template>",
    ]
    _write(split_proj / "split.md", "\n".join(lines) + "\n")

    def _failing_loader(_enc: str) -> TokenEncoder:
        raise OSError("offline cache unavailable")

    # Exercise offline fallback probe path as well as exact FakeTokenEncoder.
    split_diags_fake = [
        d
        for d in validate_project(
            split_proj,
            config=ProjectCheckConfig(
                chunk_size=20,
                chunk_overlap=10,
                encoder_loader=lambda _enc: FakeTokenEncoder(),
            ),
            display_root=tmp_path,
        )
        if d.rule == RULE_CHUNK
    ]
    assert len(split_diags_fake) == 2
    assert all(d.severity is Severity.WARNING for d in split_diags_fake)
    assert any("Markdown table" in d.message for d in split_diags_fake)
    assert any("<output_template>" in d.message for d in split_diags_fake)

    split_diags_fallback = [
        d
        for d in validate_project(
            split_proj,
            config=ProjectCheckConfig(
                chunk_size=20,
                chunk_overlap=10,
                encoder_loader=_failing_loader,
            ),
            display_root=tmp_path,
        )
        if d.rule == RULE_CHUNK
    ]
    assert len(split_diags_fallback) >= 1
    assert all(d.severity is Severity.WARNING for d in split_diags_fallback)


def test_proj_craft_001_detects_duplication_and_negation_density(
    tmp_path: Path,
) -> None:
    proj = tmp_path / "craft"
    shared_clause = (
        "Always establish verified primary sources before summarizing tradeoffs "
        "for stakeholders."
    )
    _write(
        proj / "MAIN.md",
        _routed_main(["dup.md", "neg.md", "redirects.md"]) + f"\n{shared_clause}\n",
    )
    _write(
        proj / "dup.md",
        "# Duplicate\n\n"
        f"{shared_clause}\n"
        "Never guess once.\n",  # Only 1 negation (< min_negation_count=3)
    )
    _write(
        proj / "neg.md",
        "# Negation Heavy\n\n"
        "Never guess metrics. Do not invent citations. "
        "Avoid vague summaries. Must not skip validation.\n",
    )
    _write(
        proj / "redirects.md",
        "# Redirects Only\n\n"
        "Do not audit here; use `dup.md`. "
        "Never run checks here; see `neg.md`. "
        "Do not handle routing here (use `MAIN.md`).\n",
    )

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    craft_diags = [d for d in diags if d.rule == RULE_CRAFT]

    assert all(d.severity is Severity.WARNING for d in craft_diags)
    dup_diags = [d for d in craft_diags if "Cross-file prose duplication" in d.message]
    neg_diags = [
        d for d in craft_diags if "Elevated behavioral negation density" in d.message
    ]

    assert len(dup_diags) == 1
    assert dup_diags[0].path == "craft/MAIN.md"
    assert "dup.md" in dup_diags[0].message

    assert len(neg_diags) == 1
    assert neg_diags[0].path == "craft/neg.md"
    assert neg_diags[0].line == 3


def test_proj_craft_001_strips_yaml_frontmatter_before_analysis(
    tmp_path: Path,
) -> None:
    proj = tmp_path / "craft-fm"
    shared_fm = (
        "---\n"
        "name: shared\n"
        "description: Never invent facts. Do not guess. Avoid speculation. "
        "Must not fabricate citations.\n"
        "compatibility: Requires connected workspace data tools and web search.\n"
        "metadata:\n"
        "  version: '1.1'\n"
        "---\n\n"
    )
    _write(proj / "MAIN.md", _routed_main(["first.md", "second.md"]))
    _write(proj / "first.md", shared_fm + "# First\n\nDistinct alpha body text.\n")
    _write(proj / "second.md", shared_fm + "# Second\n\nDistinct beta body text.\n")

    diags = validate_project(
        proj,
        config=ProjectCheckConfig(force_token_fallback=True),
        display_root=tmp_path,
    )
    assert [d for d in diags if d.rule == RULE_CRAFT] == []
