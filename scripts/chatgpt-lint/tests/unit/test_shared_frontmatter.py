from __future__ import annotations

import pytest
import yaml

from lib.shared import FrontmatterStatus, parse_frontmatter

pytestmark = pytest.mark.unit


def test_parse_frontmatter_valid_lf() -> None:
    doc = (
        "---\n"
        "name: write-recipe\n"
        "description: Drafts a full recipe.\n"
        "metadata:\n"
        '  version: "1.1"\n'
        "---\n"
        "# Heading\n"
        "Body line.\n"
    )

    result = parse_frontmatter(doc)

    assert result.status is FrontmatterStatus.OK
    assert result.data == {
        "name": "write-recipe",
        "description": "Drafts a full recipe.",
        "metadata": {"version": "1.1"},
    }
    assert result.frontmatter_start_line == 1
    assert result.frontmatter_end_line == 6
    assert result.body_start_line == 7
    assert result.body == "# Heading\nBody line.\n"
    assert result.error is None
    assert result.error_line is None


def test_parse_frontmatter_handles_crlf_and_bom_and_trailing_spaces() -> None:
    doc = "\ufeff---  \r\nname: demo\r\n---\t\r\nBody line 1\r\nBody line 2\r\n"

    result = parse_frontmatter(doc)

    assert result.status is FrontmatterStatus.OK
    assert result.data == {"name": "demo"}
    assert result.frontmatter_start_line == 1
    assert result.frontmatter_end_line == 3
    assert result.body_start_line == 4
    assert result.body == "Body line 1\nBody line 2\n"


@pytest.mark.parametrize(
    "doc",
    [
        pytest.param("", id="empty"),
        pytest.param("# Just a heading\nNo frontmatter here.\n", id="plain-markdown"),
        pytest.param("----\nnot: frontmatter\n----\n", id="four-dashes"),
    ],
)
def test_parse_frontmatter_missing(doc: str) -> None:
    result = parse_frontmatter(doc)

    assert result.status is FrontmatterStatus.MISSING
    assert result.data is None
    assert result.frontmatter_start_line is None
    assert result.frontmatter_end_line is None
    assert result.body_start_line == 1
    assert result.body == doc


def test_parse_frontmatter_unclosed() -> None:
    doc = "---\nname: demo\n# Forgot closing delimiter\n"

    result = parse_frontmatter(doc)

    assert result.status is FrontmatterStatus.UNCLOSED
    assert result.data is None
    assert result.frontmatter_start_line == 1
    assert result.frontmatter_end_line is None
    assert result.body_start_line == 1
    assert result.error is not None
    assert result.error_line == 1


def test_parse_frontmatter_invalid_yaml_reports_file_line_offset() -> None:
    doc = "---\nname: ok\nbad: [unclosed\n---\nBody\n"

    result = parse_frontmatter(doc)

    assert result.status is FrontmatterStatus.INVALID_YAML
    assert result.data is None
    assert result.frontmatter_start_line == 1
    assert result.frontmatter_end_line == 4
    assert result.body_start_line == 5
    assert result.body == "Body\n"
    assert result.error is not None
    assert result.error_line is not None
    assert result.error_line >= 3


def test_parse_frontmatter_invalid_yaml_without_problem_mark(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    def raise_unmarked(_raw: str) -> object:
        raise yaml.YAMLError("generic yaml failure")

    monkeypatch.setattr("lib.shared.frontmatter.yaml.safe_load", raise_unmarked)

    result = parse_frontmatter("---\nname: x\n---\nBody\n")

    assert result.status is FrontmatterStatus.INVALID_YAML
    assert result.error == "generic yaml failure"
    assert result.error_line == 1


@pytest.mark.parametrize(
    ("raw_block", "expected_fragment"),
    [
        pytest.param("", "NoneType", id="empty-yaml"),
        pytest.param("- item1\n- item2", "list", id="yaml-list"),
        pytest.param("just a scalar string", "str", id="yaml-scalar"),
        pytest.param("1: numeric-key", "must be strings", id="non-string-key"),
    ],
)
def test_parse_frontmatter_non_mapping(
    raw_block: str,
    expected_fragment: str,
) -> None:
    doc = f"---\n{raw_block}\n---\nBody\n"

    result = parse_frontmatter(doc)

    assert result.status is FrontmatterStatus.NON_MAPPING
    assert result.data is None
    assert result.error is not None
    assert expected_fragment in result.error
    assert result.error_line == 1
    assert result.body == "Body\n"
