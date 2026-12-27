from __future__ import annotations

import pytest

from lib.shared import (
    BacktickRef,
    Heading,
    MarkdownLink,
    TagOccurrence,
    extract_code_fences,
    extract_template_slots,
    extract_xml_tag_blocks,
    parse_markdown,
)

pytestmark = pytest.mark.unit


def test_extract_code_fences_handles_backticks_tildes_and_edge_cases() -> None:
    doc = (
        "```inline`not a fence\n"
        "```python\n"
        "    ```\n"
        "x = 1\n"
        "```\n"
        "~~~~yaml\n"
        "~~~\n"
        "key: val\n"
        "~~~~\n"
        "```text\n"
        "unclosed tail"
    )

    fences, fenced_lines = extract_code_fences(doc, start_line=10)

    assert len(fences) == 3
    assert fences[0].start_line == 11
    assert fences[0].end_line == 14
    assert fences[0].info == "python"
    assert fences[0].content == "    ```\nx = 1"
    assert fences[0].closed is True

    assert fences[1].start_line == 15
    assert fences[1].end_line == 18
    assert fences[1].fence_char == "~"
    assert fences[1].fence_length == 4
    assert fences[1].content == "~~~\nkey: val"
    assert fences[1].closed is True

    assert fences[2].start_line == 19
    assert fences[2].end_line == 20
    assert fences[2].closed is False
    assert 10 not in fenced_lines
    assert {11, 12, 13, 14, 15, 16, 17, 18, 19, 20} == fenced_lines


def test_parse_markdown_extracts_headings_tables_links_and_ignores_fences() -> None:
    doc = (
        "# Main Title ###\n"
        "## Section Two\n"
        "###\n"
        'See [Guide](references/guide.md "Title") and '
        "![Diagram](<assets/arch diagram.png>) and [Blank](   ) and "
        "`[Ignored](https://example.com)`.\n"
        "Use `write-recipe.md` or `/mnt/data/research-recipes.md` "
        "but not `/mnt/data/<skill>.md`.\n"
        "\n"
        "| Skill | File | Notes |\n"
        "| :--- | :--- | ---: |\n"
        "| `write-recipe` | `write-recipe.md` | A \\| B |\n"
        "| `audit` | `audit.md` | Clean |\n"
        "\n"
        "```markdown\n"
        "# Fenced Heading\n"
        "| Fenced | Table |\n"
        "| --- | --- |\n"
        "| `fenced.md` | [Link](fenced.md) |\n"
        "```\n"
    )

    parsed = parse_markdown(doc, start_line=5)

    assert parsed.headings == (
        Heading(line=5, level=1, text="Main Title"),
        Heading(line=6, level=2, text="Section Two"),
        Heading(line=7, level=3, text=""),
    )
    assert parsed.links == (
        MarkdownLink(
            line=8,
            text="Guide",
            target="references/guide.md",
            is_image=False,
        ),
        MarkdownLink(
            line=8,
            text="Diagram",
            target="assets/arch diagram.png",
            is_image=True,
        ),
    )
    assert parsed.backtick_md_refs == (
        BacktickRef(line=9, raw="write-recipe.md", path="write-recipe.md"),
        BacktickRef(
            line=9,
            raw="/mnt/data/research-recipes.md",
            path="/mnt/data/research-recipes.md",
        ),
        BacktickRef(line=13, raw="write-recipe.md", path="write-recipe.md"),
        BacktickRef(line=14, raw="audit.md", path="audit.md"),
    )
    assert len(parsed.tables) == 1
    table = parsed.tables[0]
    assert table.start_line == 11
    assert table.end_line == 14
    assert table.headers == ("Skill", "File", "Notes")
    assert table.rows == (
        ("`write-recipe`", "`write-recipe.md`", "A | B"),
        ("`audit`", "`audit.md`", "Clean"),
    )


def test_parse_markdown_table_edge_cases() -> None:
    doc = (
        "Not a table | pipe line\n"
        "still plain text\n"
        "Col A | Col B\n"
        "--- | --- | ---\n"
        "Col A | Col B\n"
        "not-delim | ---\n"
        "H1 | H2\n"
        "--- | ---\n"
        "V1 | V2\n"
        "# Heading stops table\n"
        "A | B\n"
        ":---: | ---:\n"
        "1 | 2"
    )

    parsed = parse_markdown(doc)

    assert len(parsed.tables) == 2
    assert parsed.tables[0].start_line == 7
    assert parsed.tables[0].end_line == 9
    assert parsed.tables[0].headers == ("H1", "H2")
    assert parsed.tables[0].rows == (("V1", "V2"),)

    assert parsed.tables[1].start_line == 11
    assert parsed.tables[1].end_line == 13
    assert parsed.tables[1].rows == (("1", "2"),)


def test_extract_xml_tag_blocks_balanced_and_unmatched() -> None:
    doc = (
        "Prose mentioning `<output_template>` in inline code.\n"
        "```xml\n"
        "<output_template>\n"
        "fenced\n"
        "</output_template>\n"
        "```\n"
        "<output_template>inline body</output_template>\n"
        "<output_template>\n"
        "line 1\n"
        "line 2\n"
        "</output_template>\n"
    )

    blocks, unmatched = extract_xml_tag_blocks(doc, "output_template", start_line=1)

    assert unmatched == []
    assert len(blocks) == 2
    assert blocks[0].start_line == 7
    assert blocks[0].end_line == 7
    assert blocks[0].content == "inline body"
    assert blocks[1].start_line == 8
    assert blocks[1].end_line == 11
    assert blocks[1].content == "\nline 1\nline 2\n"


def test_extract_xml_tag_blocks_reports_nested_stray_and_unclosed() -> None:
    doc = (
        "</output_template>\n"
        "<output_template>\n"
        "<output_template>\n"
        "</output_template>\n"
        "<output_template>\n"
        "dangling\n"
    )

    blocks, unmatched = extract_xml_tag_blocks(doc, "output_template")

    assert len(blocks) == 1
    assert blocks[0].start_line == 2
    assert blocks[0].end_line == 4
    assert unmatched == [
        TagOccurrence(tag="output_template", line=1, is_closing=True),
        TagOccurrence(tag="output_template", line=3, is_closing=False),
        TagOccurrence(tag="output_template", line=5, is_closing=False),
    ]

    with pytest.raises(ValueError, match="Invalid XML tag name"):
        extract_xml_tag_blocks(doc, "bad tag!")


def test_extract_template_slots_valid_multiline_and_defects() -> None:
    doc = (
        "`tags: [{{3-8 tags}}]`\n"
        "Multi {{line\n"
        "slot}}\n"
        "```\n"
        "{{ignored_in_fence\n"
        "}}\n"
        "```\n"
        "Empty {{   }} slot.\n"
        "Stray }} close.\n"
        "Nested {{ outer {{ inner }} }}\n"
        "Unclosed {{ before fence\n"
        "```\n"
        "code\n"
        "```\n"
        "Trailing {{ unclosed at eof"
    )

    slots, issues = extract_template_slots(doc)

    assert [(s.line, s.name) for s in slots] == [
        (1, "3-8 tags"),
        (2, "line\nslot"),
        (10, "outer {{ inner"),
    ]
    assert [(i.line, i.kind) for i in issues] == [
        (8, "empty_slot"),
        (9, "unmatched_close"),
        (10, "nested_open"),
        (10, "unmatched_close"),
        (11, "unclosed_open"),
        (15, "unclosed_open"),
    ]


def test_extract_template_slots_clean_document() -> None:
    slots, issues = extract_template_slots("Hello {{name}}, welcome to {{place}}.")

    assert issues == []
    assert [(s.line, s.name, s.raw) for s in slots] == [
        (1, "name", "{{name}}"),
        (1, "place", "{{place}}"),
    ]
