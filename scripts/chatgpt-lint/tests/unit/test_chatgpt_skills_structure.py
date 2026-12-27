from __future__ import annotations

import stat
from typing import TYPE_CHECKING

import pytest

from lib.chatgpt_skills import (
    RULE_LINK,
    RULE_SCRIPT,
    check_skill_links,
    check_skill_scripts,
    validate_skill,
)
from lib.shared import Severity

if TYPE_CHECKING:
    from pathlib import Path

pytestmark = pytest.mark.unit


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def test_skill_links_valid_external_anchors_and_fences_ignored(tmp_path: Path) -> None:
    skill = tmp_path / "link-ok"
    _write(
        skill / "SKILL.md",
        "---\n"
        "name: link-ok\n"
        "description: Validates clean relative links and backticked bundle paths.\n"
        "---\n\n"
        "# Link OK\n\n"
        "- [Guide](references/guide.md#section)\n"
        "- [External](https://example.com/docs)\n"
        "- [Mail](mailto:dev@example.com)\n"
        "- [Anchor](#link-ok)\n"
        "- [QueryOnly](?tab=1)\n"
        "- Run `python3 scripts/run.py --flag` and check `references/guide.md`.\n"
        "- Mention `references/` or `scripts/<name>.py` or `https://example.com/a`.\n"
        "- Same line dup: [Guide](references/guide.md) and `references/guide.md`.\n\n"
        "```bash\n"
        "python3 scripts/does_not_exist_in_fence.py\n"
        "```\n",
    )
    _write(skill / "references" / "guide.md", "# Guide\n")
    _write(skill / "scripts" / "run.py", "print('ok')\n")

    assert validate_skill(skill, display_root=tmp_path) == []
    assert check_skill_links(skill, None) == []


def test_skill_links_missing_absolute_traversal_and_escaping_symlink(
    tmp_path: Path,
) -> None:
    outside = _write(tmp_path / "secret.md", "secret")
    skill = tmp_path / "link-bad"
    (skill / "references").mkdir(parents=True)
    (skill / "references" / "leak.md").symlink_to(outside)
    _write(
        skill / "SKILL.md",
        "---\n"
        "name: link-bad\n"
        "description: Exercises broken, absolute, traversing, and symlink links.\n"
        "---\n\n"
        "- [Missing](references/missing.md)\n"
        "- [Absolute](/etc/passwd)\n"
        "- [Traversal](../secret.md)\n"
        "- [Symlink](references/leak.md)\n"
        "- Missing `scripts/missing.py`, dup [A](references/missing.md) "
        "[B](references/missing.md)\n"
        "- Backtick escape `../scripts/other.py` and dir `assets/subdir`.\n",
    )
    (skill / "assets" / "subdir").mkdir(parents=True)

    diags = [
        d for d in validate_skill(skill, display_root=tmp_path) if d.rule == RULE_LINK
    ]
    assert all(d.severity is Severity.ERROR for d in diags)
    messages = [d.message for d in diags]
    assert any("references/missing.md" in m and "does not exist" in m for m in messages)
    assert any("/etc/passwd" in m and "relative path" in m for m in messages)
    assert any("../secret.md" in m and "escapes" in m for m in messages)
    assert any("references/leak.md" in m and "escapes" in m for m in messages)
    assert any("scripts/missing.py" in m and "does not exist" in m for m in messages)
    assert any("../scripts/other.py" in m and "escapes" in m for m in messages)
    assert any("assets/subdir" in m and "does not exist" in m for m in messages)


@pytest.mark.parametrize(
    "bad_filename",
    ["run.sh", "setup.bash", "index.js", "app.ts", "mod.mjs", "util.cjs"],
)
def test_skill_scripts_rejects_disallowed_non_python_extensions(
    tmp_path: Path,
    bad_filename: str,
) -> None:
    skill = tmp_path / "polyglot-skill"
    _write(skill / "scripts" / bad_filename, "echo hi\n")

    diags, parsed = check_skill_scripts(skill, display_root=tmp_path)
    assert parsed == []
    assert len(diags) == 1
    assert diags[0].rule == RULE_SCRIPT
    assert diags[0].severity is Severity.ERROR
    assert "Python-only" in diags[0].message


def test_skill_scripts_ast_syntax_non_utf8_executable_symlink_and_harmless_files(
    tmp_path: Path,
) -> None:
    outside_py = _write(tmp_path / "outside.py", "x = 1\n")
    skill = tmp_path / "script-cases"
    _write(
        skill / "scripts" / "valid.py",
        "def add(a: int, b: int) -> int:\n    return a + b\n",
    )
    _write(skill / "scripts" / "broken.py", "def oops(:\n    pass\n")
    _write(skill / "scripts" / ".gitkeep", "")
    _write(skill / "scripts" / "README.md", "# Scripts\n")
    (skill / "scripts" / "sub").mkdir(parents=True)
    _write(skill / "scripts" / "sub" / "notes.txt", "plain text\n")
    (skill / "scripts" / "__pycache__").mkdir(parents=True)
    _write(skill / "scripts" / "__pycache__" / "valid.cpython-311.pyc", "bin")

    # Executable file without extension.
    exec_file = _write(skill / "scripts" / "runner", "plain")
    exec_file.chmod(exec_file.stat().st_mode | stat.S_IXUSR)

    # Shebang file without execute bit.
    _write(skill / "scripts" / "shebang_tool", "#!/usr/bin/env bash\necho hi\n")

    # Non-UTF8 .py file.
    bad_bytes = skill / "scripts" / "binary.py"
    bad_bytes.write_bytes(b"\xff\xfe\x00invalid")

    # Escaping symlink inside scripts/.
    (skill / "scripts" / "escape.py").symlink_to(outside_py)

    diags, parsed = check_skill_scripts(skill, display_root=tmp_path)
    assert len(parsed) == 1
    assert parsed[0].path.name == "valid.py"

    messages = [d.message for d in diags]
    assert all(d.rule == RULE_SCRIPT and d.severity is Severity.ERROR for d in diags)
    assert any("syntax error" in m.lower() for m in messages)
    assert any("not valid UTF-8" in m for m in messages)
    assert any("escapes" in m for m in messages)
    assert any("Executable non-Python file 'runner'" in m for m in messages)
    assert any("Executable non-Python file 'shebang_tool'" in m for m in messages)
    assert any("Unsupported non-Python file 'notes.txt'" in m for m in messages)


def test_skill_scripts_rejects_leaked_tests_everywhere(tmp_path: Path) -> None:
    skill = tmp_path / "leaked-tests"
    _write(skill / "tests" / "test_inside_dir.py", "def test_ok(): pass\n")
    _write(skill / "scripts" / "tests" / "test_nested.py", "def test_ok(): pass\n")
    _write(skill / "scripts" / "test_helper.py", "def test_x(): pass\n")
    _write(skill / "helper_test.py", "def test_y(): pass\n")
    _write(skill / "conftest.py", "import pytest\n")
    _write(skill / "scripts" / "clean.py", "X = 1\n")

    diags, parsed = check_skill_scripts(skill, display_root=tmp_path)
    assert len(parsed) == 2  # clean.py and scripts/test_helper.py parsed cleanly
    messages = [d.message for d in diags]
    assert sum("Leaked tests/ directory" in m for m in messages) == 2
    assert any("Leaked test file 'test_helper.py'" in m for m in messages)
    assert any("Leaked test file 'helper_test.py'" in m for m in messages)
    assert any("Leaked test file 'conftest.py'" in m for m in messages)
    # Files inside tests/ are not double-reported as standalone leaked test files.
    assert not any("test_inside_dir.py" in m for m in messages)


def test_skill_links_strips_anchors_and_queries_from_backtick_refs(
    tmp_path: Path,
) -> None:
    skill = tmp_path / "anchor-refs"
    _write(skill / "references" / "guide.md", "# Guide\n")
    _write(
        skill / "SKILL.md",
        "---\n"
        "name: anchor-refs\n"
        "description: Validates anchored backtick references cleanly.\n"
        "---\n\n"
        "Read `references/guide.md#section` and `references/guide.md?v=1`.\n",
    )

    assert validate_skill(skill, display_root=tmp_path) == []
