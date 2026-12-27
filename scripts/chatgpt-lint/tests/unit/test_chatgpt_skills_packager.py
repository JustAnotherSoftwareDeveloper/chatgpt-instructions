from __future__ import annotations

import os
import stat
import zipfile
from pathlib import Path

import pytest

from lib.chatgpt_skills import (
    PackageConfig,
    SkillDiscoveryError,
    SkillPackagingError,
    package_skill,
    package_skills,
)

pytestmark = pytest.mark.unit


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _make_clean_skill(root: Path, name: str = "demo-skill") -> Path:
    skill = root / name
    _write(
        skill / "SKILL.md",
        f"---\n"
        f"name: {name}\n"
        f"description: Validates and normalizes structured data tables offline.\n"
        f"---\n\n"
        f"# {name}\n\n"
        f"Use [reference](references/spec.md) and `python3 scripts/run.py`.\n",
    )
    _write(skill / "references" / "spec.md", "# Spec\n\nDetails.\n")
    script = _write(skill / "scripts" / "run.py", "def main() -> int:\n    return 0\n")
    script.chmod(0o755)
    _write(
        skill / "agents" / "openai.yaml",
        "interface:\n"
        f"  display_name: {name}\n"
        "  short_description: Normalize and verify structured tables locally.\n"
        "policy:\n"
        "  allow_implicit_invocation: true\n",
    )
    return skill


def test_package_config_rejects_non_positive_bounds() -> None:
    with pytest.raises(ValueError, match="max_files"):
        PackageConfig(max_files=0)
    with pytest.raises(ValueError, match="max_uncompressed_file_bytes"):
        PackageConfig(max_uncompressed_file_bytes=0)
    with pytest.raises(ValueError, match="max_archive_bytes"):
        PackageConfig(max_archive_bytes=-1)


def test_package_skill_layout_determinism_and_junk_exclusion(tmp_path: Path) -> None:
    skill = _make_clean_skill(tmp_path / "skills", "alpha-tool")
    # Add OS, Python cache, and hidden artifacts that must be excluded.
    _write(skill / ".DS_Store", "junk")
    _write(skill / "Thumbs.db", "junk")
    _write(skill / ".env", "SECRET=1")
    _write(skill / ".hidden" / "notes.md", "hidden")
    _write(skill / "__MACOSX" / "ghost", "junk")
    _write(skill / "scripts" / "__pycache__" / "run.cpython-311.pyc", "bytecode")
    _write(skill / "scripts" / "stale.pyc", "bytecode")

    out_dir = tmp_path / "dist"
    first = package_skill(skill, out_dir)
    first_bytes = first.archive_path.read_bytes()

    # Touch mtime and re-package to confirm byte-for-byte determinism.
    os.utime(skill / "SKILL.md", (1_700_000_000, 1_700_000_000))
    second = package_skill(skill, out_dir)
    second_bytes = second.archive_path.read_bytes()

    assert first_bytes == second_bytes
    assert first.skill_name == "alpha-tool"
    assert first.archive_path == out_dir / "alpha-tool.zip"
    assert first.entries == (
        "alpha-tool/SKILL.md",
        "alpha-tool/agents/openai.yaml",
        "alpha-tool/references/spec.md",
        "alpha-tool/scripts/run.py",
    )
    assert first.file_count == 4
    assert first.archive_bytes == len(first_bytes)
    assert first.uncompressed_bytes > 0
    assert stat.S_IMODE(first.archive_path.stat().st_mode) == 0o644

    with zipfile.ZipFile(first.archive_path, "r") as zf:
        assert zf.testzip() is None
        assert zf.namelist() == list(first.entries)
        for info in zf.infolist():
            assert info.date_time == (2020, 1, 1, 0, 0, 0)
            assert info.filename.startswith("alpha-tool/")
        run_info = zf.getinfo("alpha-tool/scripts/run.py")
        md_info = zf.getinfo("alpha-tool/SKILL.md")
        assert stat.S_IMODE(run_info.external_attr >> 16) == 0o755
        assert stat.S_IMODE(md_info.external_attr >> 16) == 0o644


def test_package_skill_symlink_handling(tmp_path: Path) -> None:
    skill = _make_clean_skill(tmp_path / "skills", "sym-skill")
    out_dir = tmp_path / "dist"

    # Intra-skill file symlink is dereferenced safely.
    intra = skill / "references" / "alias.md"
    intra.symlink_to(skill / "references" / "spec.md")
    result = package_skill(skill, out_dir)
    assert "sym-skill/references/alias.md" in result.entries
    intra.unlink()

    # Broken symlink fails cleanly.
    broken = skill / "references" / "broken.md"
    broken.symlink_to(skill / "references" / "does-not-exist.md")
    with pytest.raises(SkillPackagingError, match="Broken symlink"):
        package_skill(skill, out_dir)
    broken.unlink()

    # Escaping file symlink fails cleanly.
    outside = _write(tmp_path / "outside.txt", "secret")
    escape = skill / "references" / "escape.md"
    escape.symlink_to(outside)
    with pytest.raises(SkillPackagingError, match="escapes the skill directory"):
        package_skill(skill, out_dir)
    escape.unlink()

    # Directory symlink fails cleanly.
    dir_sym = skill / "linked_dir"
    dir_sym.symlink_to(skill / "references", target_is_directory=True)
    with pytest.raises(SkillPackagingError, match="Directory symlink"):
        package_skill(skill, out_dir)
    dir_sym.unlink()

    # Non-regular file (FIFO) fails cleanly.
    fifo = skill / "references" / "pipe"
    os.mkfifo(fifo)
    with pytest.raises(SkillPackagingError, match="Non-regular file"):
        package_skill(skill, out_dir)


def test_package_skill_manifest_and_path_errors(tmp_path: Path) -> None:
    out_dir = tmp_path / "dist"

    with pytest.raises(SkillPackagingError, match="does not exist"):
        package_skill(tmp_path / "missing", out_dir)

    skill = _make_clean_skill(tmp_path / "skills", "bad-skill")
    file_out = _write(tmp_path / "not-a-dir", "x")
    with pytest.raises(SkillPackagingError, match="not a directory"):
        package_skill(skill, file_out)

    with pytest.raises(SkillPackagingError, match="must not be inside skill"):
        package_skill(skill, skill / "dist")

    # Duplicate nested SKILL.md violates OpenAI single-manifest rule.
    _write(skill / "references" / "skill.md", "# Duplicate\n")
    with pytest.raises(SkillPackagingError, match=r"multiple SKILL\.md"):
        package_skill(skill, out_dir)
    (skill / "references" / "skill.md").unlink()

    # Missing root SKILL.md fails cleanly.
    (skill / "SKILL.md").unlink()
    with pytest.raises(SkillPackagingError, match=r"missing required root SKILL\.md"):
        package_skill(skill, out_dir)

    # Filesystem root has no valid skill directory name.
    with pytest.raises(SkillPackagingError, match="valid directory name"):
        package_skill(Path("/"), out_dir)


def test_package_skills_resolves_dot_and_dotdot_targets(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    skill = _make_clean_skill(tmp_path / "skills", "dot-skill")
    out_dir = tmp_path / "dist"

    monkeypatch.chdir(skill)
    packaged_dot, diagnostics_dot = package_skills(Path("."), out_dir, strict=True)
    assert diagnostics_dot == []
    assert len(packaged_dot) == 1
    assert packaged_dot[0].skill_name == "dot-skill"
    assert packaged_dot[0].archive_path == out_dir / "dot-skill.zip"
    assert packaged_dot[0].entries[0] == "dot-skill/SKILL.md"

    monkeypatch.chdir(skill / "references")
    out_dir_parent = tmp_path / "dist-parent"
    packaged_up, diagnostics_up = package_skills(
        Path(".."), out_dir_parent, strict=True
    )
    assert diagnostics_up == []
    assert len(packaged_up) == 1
    assert packaged_up[0].skill_name == "dot-skill"
    assert packaged_up[0].archive_path == out_dir_parent / "dot-skill.zip"


def test_package_skill_enforces_size_and_file_count_limits(tmp_path: Path) -> None:
    skill = _make_clean_skill(tmp_path / "skills", "limited-skill")
    out_dir = tmp_path / "dist"

    with pytest.raises(SkillPackagingError, match="per-file limit"):
        package_skill(
            skill, out_dir, config=PackageConfig(max_uncompressed_file_bytes=10)
        )

    with pytest.raises(SkillPackagingError, match="archive limit"):
        package_skill(skill, out_dir, config=PackageConfig(max_files=2))

    with pytest.raises(SkillPackagingError, match="exceeding the 10-byte limit"):
        package_skill(skill, out_dir, config=PackageConfig(max_archive_bytes=10))

    # No partial archive or temporary file left behind on failure.
    assert list(out_dir.glob("*")) == []


def test_package_skills_discovery_and_transactional_validation(tmp_path: Path) -> None:
    empty_skills = tmp_path / "skills"
    empty_skills.mkdir()
    with pytest.raises(SkillPackagingError, match="No Global ChatGPT Skill"):
        package_skills(empty_skills, tmp_path / "dist")

    with pytest.raises(SkillDiscoveryError):
        package_skills(tmp_path / "nope", tmp_path / "dist")

    _make_clean_skill(empty_skills, "alpha-skill")
    warn_skill = empty_skills / "beta-warn"
    _write(
        warn_skill / "SKILL.md",
        "---\n"
        "name: beta-warn\n"
        "description: I can help with everything in this workspace.\n"
        "---\n\n"
        "# Beta Warn\n",
    )

    # Strict mode blocks packaging when any skill has warnings -> 0 archives written.
    strict_out = tmp_path / "dist-strict"
    packaged, diagnostics = package_skills(empty_skills, strict_out, strict=True)
    assert packaged == []
    assert any(d.rule == "SKILL-SIZE-001" for d in diagnostics)
    assert not strict_out.exists()

    # Non-strict mode packages both skills and returns warnings.
    non_strict_out = tmp_path / "dist-non-strict"
    packaged, diagnostics = package_skills(empty_skills, non_strict_out, strict=False)
    assert [item.skill_name for item in packaged] == ["alpha-skill", "beta-warn"]
    assert len(diagnostics) >= 1
    assert all(d.rule == "SKILL-SIZE-001" for d in diagnostics)

    # Validation error in one skill blocks packaging all skills transactionally.
    _write(warn_skill / "scripts" / "bad.sh", "echo nope\n")
    err_out = tmp_path / "dist-err"
    packaged, diagnostics = package_skills(empty_skills, err_out, strict=False)
    assert packaged == []
    assert any(d.rule == "SKILL-SCRIPT-001" for d in diagnostics)
    assert not err_out.exists()

    # validate=False skips validator and packages directly.
    skip_out = tmp_path / "dist-skip"
    packaged, diagnostics = package_skills(
        empty_skills, skip_out, validate=False, strict=True
    )
    assert [item.skill_name for item in packaged] == ["alpha-skill", "beta-warn"]
    assert diagnostics == []
