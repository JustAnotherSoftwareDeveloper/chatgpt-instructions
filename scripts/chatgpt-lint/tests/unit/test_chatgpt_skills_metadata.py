from __future__ import annotations

import ast
from pathlib import Path

import pytest
import yaml

from lib.chatgpt_skills import (
    RULE_FRONTMATTER,
    RULE_OPENAI_YAML,
    RULE_SIZE,
    SkillCheckConfig,
    SkillDiscoveryError,
    check_frontmatter,
    check_openai_yaml,
    check_skill_size,
    discover_skill_dirs,
    format_display_path,
    validate_skill,
    validate_skills,
)
from lib.shared import Severity

pytestmark = pytest.mark.unit


def _write(path: Path, content: str) -> Path:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    return path


def _make_valid_skill(root: Path, name: str = "csv-cleaner") -> Path:
    skill_dir = root / name
    _write(
        skill_dir / "SKILL.md",
        f"---\n"
        f"name: {name}\n"
        f"description: Cleans malformed CSV exports into normalized UTF-8 tables.\n"
        f"compatibility: Python 3.11+ standard library only.\n"
        f"metadata:\n"
        f"  owner: data-tools\n"
        f"  version: '1.0'\n"
        f"---\n\n"
        f"# CSV Cleaner\n\n"
        f"Use [reference guide](references/guide.md) and `scripts/clean.py`.\n",
    )
    _write(skill_dir / "references" / "guide.md", "# Guide\n\nDetails here.\n")
    _write(skill_dir / "scripts" / "clean.py", "def run() -> int:\n    return 0\n")
    _write(skill_dir / "assets" / "icon.svg", "<svg></svg>\n")
    _write(
        skill_dir / "agents" / "openai.yaml",
        "interface:\n"
        "  display_name: CSV Cleaner\n"
        "  short_description: Clean and normalize malformed CSV exports quickly.\n"
        "  icon_small: ./assets/icon.svg\n"
        "  icon_large: assets/icon.svg\n"
        "  brand_color: '#2563EB'\n"
        "  default_prompt: 'Use @csv-cleaner to normalize this file.'\n"
        "policy:\n"
        "  allow_implicit_invocation: false\n"
        "dependencies:\n"
        "  tools:\n"
        "    - type: mcp\n"
        "      value: files\n"
        "      description: Local workspace files\n"
        "      transport: stdio\n"
        "      url: https://example.com/mcp\n",
    )
    return skill_dir


def test_chatgpt_skills_library_has_zero_click_imports() -> None:
    lib_dir = Path(__file__).resolve().parents[2] / "src" / "lib" / "chatgpt_skills"
    py_files = sorted(lib_dir.glob("*.py"))
    assert py_files
    for py_file in py_files:
        tree = ast.parse(py_file.read_text(encoding="utf-8"), filename=str(py_file))
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                assert all(alias.name != "click" for alias in node.names)
            elif isinstance(node, ast.ImportFrom):
                assert node.module != "click"


def test_config_and_discovery_and_display_path(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="max_skill_lines"):
        SkillCheckConfig(max_skill_lines=0)

    with pytest.raises(SkillDiscoveryError, match="does not exist"):
        discover_skill_dirs(tmp_path / "missing")

    plain_file = _write(tmp_path / "file.txt", "hi")
    with pytest.raises(SkillDiscoveryError, match="not a directory"):
        discover_skill_dirs(plain_file)

    # Single skill dir with SKILL.md.
    skill = _make_valid_skill(tmp_path / "skills", "alpha-skill")
    assert discover_skill_dirs(skill) == [skill]

    # Parent skills/ dir containing subdirs where at least one has SKILL.md.
    (tmp_path / "skills" / ".hidden").mkdir()
    (tmp_path / "skills" / "beta-skill").mkdir()
    assert discover_skill_dirs(tmp_path / "skills") == [
        skill,
        tmp_path / "skills" / "beta-skill",
    ]

    # Single skill dir missing SKILL.md but containing scripts/ subdir.
    partial_skill = tmp_path / "partial-skill"
    (partial_skill / "scripts").mkdir(parents=True)
    assert discover_skill_dirs(partial_skill) == [partial_skill]

    # Parent dir with multiple broken skill dirs (neither has SKILL.md nor bundle dirs).
    broken_parent = tmp_path / "broken-parent"
    (broken_parent / "one").mkdir(parents=True)
    (broken_parent / "two").mkdir(parents=True)
    assert discover_skill_dirs(broken_parent) == [
        broken_parent / "one",
        broken_parent / "two",
    ]

    # Empty dir returns itself.
    empty_dir = tmp_path / "empty"
    empty_dir.mkdir()
    assert discover_skill_dirs(empty_dir) == [empty_dir]

    # format_display_path branches.
    assert format_display_path(skill, tmp_path / "skills") == "alpha-skill"
    assert format_display_path(skill, skill) == "."
    assert format_display_path(skill, tmp_path / "other") == skill.as_posix()
    assert format_display_path(skill, None) == skill.as_posix()


def test_valid_skill_passes_all_rules_cleanly(tmp_path: Path) -> None:
    skill = _make_valid_skill(tmp_path)
    assert validate_skill(skill, display_root=tmp_path) == []
    assert validate_skills(skill) == []


def test_frontmatter_missing_unclosed_invalid_and_non_mapping(tmp_path: Path) -> None:
    empty_skill = tmp_path / "empty-skill"
    empty_skill.mkdir()
    missing_diags = validate_skill(empty_skill, display_root=tmp_path)
    assert len(missing_diags) == 1
    assert missing_diags[0].rule == RULE_FRONTMATTER
    assert missing_diags[0].severity is Severity.ERROR
    assert check_frontmatter(empty_skill, None, display_root=tmp_path) == missing_diags
    assert check_skill_size(None) == []

    no_fm = tmp_path / "no-fm"
    _write(no_fm / "SKILL.md", "# Heading without frontmatter\n")
    no_fm_diags = validate_skill(no_fm, display_root=tmp_path)
    assert any(
        d.rule == RULE_FRONTMATTER and "begin with valid YAML" in d.message
        for d in no_fm_diags
    )

    bad_yaml = tmp_path / "bad-yaml"
    _write(bad_yaml / "SKILL.md", "---\nname: [unclosed\n---\n# Body\n")
    bad_yaml_diags = validate_skill(bad_yaml, display_root=tmp_path)
    assert any(d.rule == RULE_FRONTMATTER for d in bad_yaml_diags)

    non_map = tmp_path / "non-map"
    _write(non_map / "SKILL.md", "---\n- just-a-list\n---\n# Body\n")
    non_map_diags = validate_skill(non_map, display_root=tmp_path)
    assert any(
        d.rule == RULE_FRONTMATTER and "mapping" in d.message for d in non_map_diags
    )


def test_frontmatter_schema_bounds_and_opencode_keys(tmp_path: Path) -> None:
    # Missing required name and description.
    missing_keys = tmp_path / "missing-keys"
    _write(missing_keys / "SKILL.md", "---\ncompatibility: ok\n---\n# Body\n")
    diags = validate_skill(missing_keys, display_root=tmp_path)
    assert any("missing required key 'name'" in d.message for d in diags)
    assert any("missing required key 'description'" in d.message for d in diags)

    # Non-string name, empty description, OpenCode keys, and bad optional fields.
    bad_types = tmp_path / "bad-types"
    _write(
        bad_types / "SKILL.md",
        "---\n"
        "name: 123\n"
        "description: '   '\n"
        "compatibility: 42\n"
        "metadata: not-a-mapping\n"
        "selection:\n"
        "  role: owner\n"
        "class: operation\n"
        "---\n# Body\n",
    )
    diags = validate_skill(bad_types, display_root=tmp_path)
    messages = [d.message for d in diags if d.rule == RULE_FRONTMATTER]
    assert any("'name' must be a non-empty string" in m for m in messages)
    assert any("'description' must be a non-empty string" in m for m in messages)
    assert any("'compatibility' must be a string" in m for m in messages)
    assert any("'metadata' must be a mapping" in m for m in messages)
    assert any("OpenCode-only frontmatter key 'selection'" in m for m in messages)
    assert any("OpenCode-only frontmatter key 'class'" in m for m in messages)

    # Overlong name, invalid pattern, dir mismatch, overlong desc/compat,
    # and non-string metadata value.
    long_name = "Bad_Name--" + ("x" * 60)
    bad_bounds = tmp_path / "valid-dir"
    _write(
        bad_bounds / "SKILL.md",
        f"---\n"
        f"name: {long_name}\n"
        f"description: {'a' * 1025}\n"
        f"compatibility: {'c' * 501}\n"
        f"metadata:\n"
        f"  version: 2\n"
        f"---\n# Body\n",
    )
    diags = validate_skill(bad_bounds, display_root=tmp_path)
    messages = [d.message for d in diags if d.rule == RULE_FRONTMATTER]
    assert any("exceeds 64 characters" in m for m in messages)
    assert any("lowercase alphanumeric" in m for m in messages)
    assert any("must match skill directory name" in m for m in messages)
    assert any("exceeds 1024 characters" in m for m in messages)
    assert any("exceeds 500 characters" in m for m in messages)
    assert any("map string keys to string values" in m for m in messages)

    # Key lookup fallback when key is formatted inside an inline flow dict.
    flow_fm = tmp_path / "flow-fm"
    _write(
        flow_fm / "SKILL.md",
        "---\n{name: flow-fm, description: '   '}\n---\n# Body\n",
    )
    flow_diags = validate_skill(flow_fm, display_root=tmp_path)
    assert any(d.rule == RULE_FRONTMATTER and d.line == 1 for d in flow_diags)


def test_openai_yaml_validation_and_edge_cases(tmp_path: Path) -> None:
    # Optional file absent -> no diagnostics.
    no_yaml = tmp_path / "no-yaml"
    no_yaml.mkdir()
    assert check_openai_yaml(no_yaml, display_root=tmp_path) == []

    # Escaping symlink for agents/openai.yaml itself.
    outside_yaml = _write(
        tmp_path / "outside.yaml", "policy:\n  allow_implicit_invocation: true\n"
    )
    sym_skill = tmp_path / "sym-yaml"
    (sym_skill / "agents").mkdir(parents=True)
    (sym_skill / "agents" / "openai.yaml").symlink_to(outside_yaml)
    sym_diags = check_openai_yaml(sym_skill, display_root=tmp_path)
    assert len(sym_diags) == 1
    assert sym_diags[0].rule == RULE_OPENAI_YAML
    assert "escapes" in sym_diags[0].message

    # Directory where agents/openai.yaml is expected to be a file.
    dir_skill = tmp_path / "dir-yaml"
    (dir_skill / "agents" / "openai.yaml").mkdir(parents=True)
    dir_diags = check_openai_yaml(dir_skill, display_root=tmp_path)
    assert any("regular file" in d.message for d in dir_diags)

    # Malformed YAML syntax.
    bad_syntax = tmp_path / "bad-yaml-syntax"
    _write(
        bad_syntax / "agents" / "openai.yaml", "interface:\n  display_name: [broken\n"
    )
    syntax_diags = check_openai_yaml(bad_syntax, display_root=tmp_path)
    assert any(d.rule == RULE_OPENAI_YAML and d.line == 3 for d in syntax_diags)

    # Non-mapping root and non-string top-level key.
    list_root = tmp_path / "list-root"
    _write(list_root / "agents" / "openai.yaml", "- item\n")
    assert any(
        "mapping with string keys" in d.message for d in check_openai_yaml(list_root)
    )

    int_key = tmp_path / "int-key"
    _write(int_key / "agents" / "openai.yaml", "123: value\n")
    assert any(
        "mapping with string keys" in d.message for d in check_openai_yaml(int_key)
    )

    # Non-mapping sections for interface, policy, dependencies.
    bad_sections = tmp_path / "bad-sections"
    _write(
        bad_sections / "agents" / "openai.yaml",
        "interface: bad\npolicy: bad\ndependencies: bad\n",
    )
    sec_diags = check_openai_yaml(bad_sections)
    assert len(sec_diags) == 3

    # Interface errors: missing display_name, non-string/out-of-range short_description,
    # bad icon types/paths/traversal/symlink/missing, bad brand_color.
    outside_icon = _write(tmp_path / "outside.svg", "<svg/>")
    iface_bad = tmp_path / "iface-bad"
    (iface_bad / "assets").mkdir(parents=True)
    (iface_bad / "assets" / "escape.svg").symlink_to(outside_icon)
    _write(
        iface_bad / "agents" / "openai.yaml",
        "interface:\n"
        "  short_description: too short\n"
        "  icon_small: ''\n"
        "  icon_large: /etc/passwd\n"
        "  icon: assets/escape.svg\n"
        "  brand_color: 123\n"
        "  default_prompt: '   '\n",
    )
    iface_diags = check_openai_yaml(iface_bad)
    iface_msgs = [d.message for d in iface_diags]
    assert any("display_name is required" in m for m in iface_msgs)
    assert any("between 25 and 64" in m for m in iface_msgs)
    assert any("icon_small must be a non-empty" in m for m in iface_msgs)
    assert any("icon_large" in m and "relative path" in m for m in iface_msgs)
    assert any("icon" in m and "escapes" in m for m in iface_msgs)
    assert any("brand_color must be a non-empty string" in m for m in iface_msgs)
    assert any("default_prompt must be a non-empty string" in m for m in iface_msgs)

    # Interface missing icon file & non-string short_description & URL icon.
    iface_bad2 = tmp_path / "iface-bad-2"
    _write(
        iface_bad2 / "agents" / "openai.yaml",
        "interface:\n"
        "  display_name: Valid Name\n"
        "  short_description: 99\n"
        "  icon_small: assets/missing.svg\n"
        "  icon_large: https://example.com/icon.svg\n",
    )
    iface2_msgs = [d.message for d in check_openai_yaml(iface_bad2)]
    assert any("short_description must be a non-empty string" in m for m in iface2_msgs)
    assert any("does not resolve to an existing file" in m for m in iface2_msgs)
    assert any("must be a relative path" in m for m in iface2_msgs)

    # Policy: empty mapping ok; int/str allow_implicit_invocation rejected; bool ok.
    pol_empty = tmp_path / "pol-empty"
    _write(
        pol_empty / "agents" / "openai.yaml",
        "interface:\n  display_name: Minimal\npolicy: {}\ndependencies: {}\n",
    )
    assert check_openai_yaml(pol_empty) == []

    for bad_bool in ("1", '"true"', "null"):
        slug = bad_bool.strip('"')
        pol_bad = tmp_path / f"pol-bad-{slug}"
        _write(
            pol_bad / "agents" / "openai.yaml",
            f"policy:\n  allow_implicit_invocation: {bad_bool}\n",
        )
        assert any(
            "allow_implicit_invocation must be a boolean" in d.message
            for d in check_openai_yaml(pol_bad)
        )

    # Dependencies: tools non-list, non-dict item, missing type, invalid optional field.
    dep_non_list = tmp_path / "dep-non-list"
    _write(
        dep_non_list / "agents" / "openai.yaml", "dependencies:\n  tools: not-list\n"
    )
    assert any("must be a list" in d.message for d in check_openai_yaml(dep_non_list))

    dep_bad_items = tmp_path / "dep-bad-items"
    _write(
        dep_bad_items / "agents" / "openai.yaml",
        "dependencies:\n"
        "  tools:\n"
        "    - not-a-dict\n"
        "    - value: 123\n"
        "      description: ''\n"
        "    - type: mcp\n"
        "      transport: stdio\n",
    )
    dep_msgs = [d.message for d in check_openai_yaml(dep_bad_items)]
    assert any("tools[0] must be a YAML mapping" in m for m in dep_msgs)
    assert any("tools[1].type is required" in m for m in dep_msgs)
    assert any("tools[1].value must be a non-empty string" in m for m in dep_msgs)
    assert any("tools[1].description must be a non-empty string" in m for m in dep_msgs)


def test_openai_yaml_unmarked_yaml_error(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    skill = tmp_path / "unmarked"
    _write(skill / "agents" / "openai.yaml", "policy: {}\n")

    def _raise_plain_yaml_error(_text: str) -> object:
        raise yaml.YAMLError("synthetic unmarked error")

    monkeypatch.setattr(yaml, "safe_load", _raise_plain_yaml_error)
    diags = check_openai_yaml(skill)
    assert len(diags) == 1
    assert diags[0].line == 1
    assert "synthetic unmarked error" in diags[0].message


def test_skill_size_line_budget_and_trigger_phrasing(tmp_path: Path) -> None:
    skill = tmp_path / "size-test"
    long_body = "\n".join(f"Line {idx}" for idx in range(510))
    _write(
        skill / "SKILL.md",
        "---\n"
        "name: size-test\n"
        "description: I can act as a general helper for anything in my workspace.\n"
        "---\n\n"
        f"{long_body}\n",
    )
    diags = validate_skill(skill, display_root=tmp_path)
    size_diags = [d for d in diags if d.rule == RULE_SIZE]
    assert len(size_diags) == 3
    assert all(d.severity is Severity.WARNING for d in size_diags)
    messages = [d.message for d in size_diags]
    assert any("exceeding the 500-line" in m for m in messages)
    assert any("catchall phrasing" in m for m in messages)
    assert any("first-person phrasing" in m for m in messages)

    # Missing description -> size check skips description phrasing checks.
    no_desc = tmp_path / "no-desc"
    _write(no_desc / "SKILL.md", "---\nname: no-desc\n---\nShort body.\n")
    no_desc_diags = validate_skill(no_desc, display_root=tmp_path)
    assert not any(d.rule == RULE_SIZE for d in no_desc_diags)


def test_openai_yaml_rejects_non_utf8_and_unknown_keys(tmp_path: Path) -> None:
    bad_utf8 = tmp_path / "bad-yaml-utf8"
    (bad_utf8 / "agents").mkdir(parents=True)
    (bad_utf8 / "agents" / "openai.yaml").write_bytes(b"\xff\xfe\x00invalid")
    utf8_diags = check_openai_yaml(bad_utf8, display_root=tmp_path)
    assert len(utf8_diags) == 1
    assert utf8_diags[0].rule == RULE_OPENAI_YAML
    assert "not valid UTF-8" in utf8_diags[0].message

    typos = tmp_path / "typo-yaml"
    _write(
        typos / "agents" / "openai.yaml",
        "polcy:\n  allow_implicit_invocation: false\n"
        "interface:\n  display_name: Typo\n  short_descripton: Bad key\n"
        "policy:\n  allow_implicit: false\n"
        "dependencies:\n  tool: []\n  tools:\n    - type: mcp\n      extra_key: x\n",
    )
    typo_msgs = [d.message for d in check_openai_yaml(typos, display_root=tmp_path)]
    assert any("Unknown top-level key 'polcy'" in m for m in typo_msgs)
    assert any("Unknown key 'short_descripton'" in m for m in typo_msgs)
    assert any("Unknown key 'allow_implicit'" in m for m in typo_msgs)
    assert any("Unknown key 'tool'" in m for m in typo_msgs)
    assert any("Unknown key 'extra_key'" in m for m in typo_msgs)


def test_skill_discovery_empty_skills_dir_and_skill_md_edge_cases(
    tmp_path: Path,
) -> None:
    # Empty parent directory named 'skills' (with optional .gitkeep) -> 0 bundles.
    empty_skills = tmp_path / "empty-parent" / "skills"
    _write(empty_skills / ".gitkeep", "")
    assert validate_skills(empty_skills) == []

    # Escaping symlink for SKILL.md itself -> SKILL-LINK-001 error.
    outside = _write(tmp_path / "outside-skill.md", "---\nname: x\n---\n")
    escape_skill = tmp_path / "escape-skill"
    escape_skill.mkdir()
    (escape_skill / "SKILL.md").symlink_to(outside)
    esc_diags = validate_skill(escape_skill, display_root=tmp_path)
    assert len(esc_diags) == 1
    assert esc_diags[0].rule == "SKILL-LINK-001"
    assert "escapes" in esc_diags[0].message

    # Directory named SKILL.md -> treated as missing SKILL.md file.
    dir_skill_md = tmp_path / "dir-skill-md"
    (dir_skill_md / "SKILL.md").mkdir(parents=True)
    dir_diags = validate_skill(dir_skill_md, display_root=tmp_path)
    assert any(
        d.rule == RULE_FRONTMATTER and "Missing required SKILL.md" in d.message
        for d in dir_diags
    )

    # Non-UTF-8 SKILL.md -> SKILL-FM-001 error (no traceback).
    bad_utf8_skill = tmp_path / "bad-utf8-skill"
    bad_utf8_skill.mkdir()
    (bad_utf8_skill / "SKILL.md").write_bytes(b"\xff\xfe\x00invalid")
    bad_diags = validate_skill(bad_utf8_skill, display_root=tmp_path)
    assert len(bad_diags) == 1
    assert bad_diags[0].rule == RULE_FRONTMATTER
    assert "not valid UTF-8" in bad_diags[0].message
