from __future__ import annotations

import pytest

from lib.shared import (
    DuplicateNgram,
    NegationMatch,
    analyze_negation_density,
    find_cross_file_duplicates,
    is_routing_redirect,
)

pytestmark = pytest.mark.unit


def test_find_cross_file_duplicates_validates_parameters() -> None:
    with pytest.raises(ValueError, match="ngram_size"):
        find_cross_file_duplicates({}, ngram_size=0)

    with pytest.raises(ValueError, match="min_files"):
        find_cross_file_duplicates({}, min_files=1)


def test_find_cross_file_duplicates_detects_shared_prose_and_ignores_fences() -> None:
    files = {
        "b.md": (
            "Short intro.\n"
            "Always verify live prices before recommending any product.\n"
            "```text\n"
            "shared code block snippet repeated verbatim across files\n"
            "```\n"
        ),
        "a.md": (
            "Always verify live prices before recommending any product.\n"
            "Always verify live prices before recommending any product.\n"
            "```text\n"
            "shared code block snippet repeated verbatim across files\n"
            "```\n"
        ),
        "c.md": "Too short.",
    }

    duplicates = find_cross_file_duplicates(files, ngram_size=6, min_files=2)

    assert duplicates == [
        DuplicateNgram(
            ngram="always verify live prices before recommending",
            files=("a.md", "b.md"),
            occurrences=(("a.md", 1), ("a.md", 2), ("b.md", 2)),
        ),
        DuplicateNgram(
            ngram="live prices before recommending any product",
            files=("a.md", "b.md"),
            occurrences=(("a.md", 1), ("a.md", 2), ("b.md", 2)),
        ),
        DuplicateNgram(
            ngram="verify live prices before recommending any",
            files=("a.md", "b.md"),
            occurrences=(("a.md", 1), ("a.md", 2), ("b.md", 2)),
        ),
    ]


def test_find_cross_file_duplicates_ignores_single_file_repetition() -> None:
    files = {
        "only.md": "alpha beta gamma delta alpha beta gamma delta",
        "other.md": "one two three four five six",
    }

    assert find_cross_file_duplicates(files, ngram_size=4, min_files=2) == []


@pytest.mark.parametrize(
    ("clause", "expected"),
    [
        pytest.param("For nutrition, see `calculate-nutrition.md`.", True, id="see-md"),
        pytest.param(
            "Do not handle shortlists here; use `find-options.md`.",
            True,
            id="do-not-use-md",
        ),
        pytest.param(
            "Do not use for shortlists (use find-options).",
            True,
            id="paren-use-skill",
        ),
        pytest.param(
            "Avoid parsing here; delegate to `parser`.",
            True,
            id="delegate-backtick",
        ),
        pytest.param(
            "Never invent missing measurements or URLs.",
            False,
            id="behavioral-negation",
        ),
        pytest.param(
            "Do not force a full recipe on every turn.",
            False,
            id="behavioral-do-not",
        ),
    ],
)
def test_is_routing_redirect(clause: str, expected: bool) -> None:
    assert is_routing_redirect(clause) is expected


def test_analyze_negation_density_counts_behavioral_and_excludes_redirects() -> None:
    doc = (
        "Never invent missing parameters. Do not use for shortlists "
        "(use find-options).\n"
        "Please do **not** force a template.\n"
        "For billing rules, do not improvise; see `billing.md`.\n"
        "\n"
        "```python\n"
        "# Never count fenced negations or do not count them.\n"
        "```\n"
        "Always check sensory cues first.\n"
    )

    report = analyze_negation_density(doc, start_line=10)

    assert report.negation_count == 2
    assert report.excluded_redirect_count == 2
    assert report.total_words == 32
    assert report.density_per_100_words == pytest.approx((2 / 32) * 100.0)
    assert report.matches == (
        NegationMatch(
            line=10,
            phrase="never",
            clause="Never invent missing parameters.",
        ),
        NegationMatch(
            line=11,
            phrase="do not",
            clause="Please do not force a template.",
        ),
    )


def test_analyze_negation_density_empty_document() -> None:
    report = analyze_negation_density("   \n\n")

    assert report.total_words == 0
    assert report.negation_count == 0
    assert report.excluded_redirect_count == 0
    assert report.density_per_100_words == 0.0
    assert report.matches == ()
