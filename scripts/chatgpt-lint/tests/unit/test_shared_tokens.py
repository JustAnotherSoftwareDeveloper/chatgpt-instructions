from __future__ import annotations

from typing import TYPE_CHECKING

import pytest

from lib.shared import (
    DEFAULT_ENCODING,
    ChunkSpan,
    count_tokens,
    count_tokens_fallback,
    simulate_chunk_boundaries,
)
from tests.conftest import FakeTokenEncoder

if TYPE_CHECKING:
    from lib.shared import TokenEncoder

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        pytest.param("", 0, id="empty"),
        pytest.param("   \n\t ", 0, id="whitespace-only"),
        pytest.param("hi!", 2, id="short-word-and-punct"),
        pytest.param("internationalization", 3, id="long-word-subword-split"),
    ],
)
def test_count_tokens_fallback(text: str, expected: int) -> None:
    assert count_tokens_fallback(text) == expected


def test_count_tokens_force_fallback() -> None:
    result = count_tokens("hello world!", force_fallback=True)

    assert result.backend == "fallback"
    assert result.encoding == DEFAULT_ENCODING
    assert result.count == count_tokens_fallback("hello world!")


def test_count_tokens_uses_injected_encoder() -> None:
    def loader(_encoding: str) -> TokenEncoder:
        return FakeTokenEncoder()

    result = count_tokens("one two three four", encoder_loader=loader)

    assert result.backend == "tiktoken"
    assert result.encoding == DEFAULT_ENCODING
    assert result.count == 4


def test_count_tokens_falls_back_or_raises_when_encoder_unavailable() -> None:
    def failing_loader(_encoding: str) -> TokenEncoder:
        raise OSError("network offline")

    fallback = count_tokens(
        "hello world",
        allow_fallback=True,
        encoder_loader=failing_loader,
    )
    assert fallback.backend == "fallback"
    assert fallback.count == count_tokens_fallback("hello world")

    with pytest.raises(RuntimeError, match="Failed to load tiktoken encoding"):
        count_tokens(
            "hello world",
            allow_fallback=False,
            encoder_loader=failing_loader,
        )


def test_count_tokens_default_loader_succeeds_or_falls_back_cleanly() -> None:
    result = count_tokens("Check default loader path.", allow_fallback=True)

    assert result.backend in {"tiktoken", "fallback"}
    assert result.count > 0


def test_simulate_chunk_boundaries_validates_arguments() -> None:
    with pytest.raises(ValueError, match="chunk_size must be > 0"):
        simulate_chunk_boundaries("text", chunk_size=0, chunk_overlap=0)

    with pytest.raises(ValueError, match="chunk_overlap"):
        simulate_chunk_boundaries("text", chunk_size=10, chunk_overlap=-1)

    with pytest.raises(ValueError, match="chunk_overlap"):
        simulate_chunk_boundaries("text", chunk_size=10, chunk_overlap=10)


def test_simulate_chunk_boundaries_empty_single_and_overlapping_chunks() -> None:
    def loader(_encoding: str) -> TokenEncoder:
        return FakeTokenEncoder()

    assert simulate_chunk_boundaries("   \n\n", encoder_loader=loader) == []

    short_spans = simulate_chunk_boundaries(
        "a b c\nd e",
        chunk_size=10,
        chunk_overlap=4,
        start_line=5,
        encoder_loader=loader,
    )
    assert short_spans == [
        ChunkSpan(index=0, start_token=0, end_token=5, start_line=5, end_line=6)
    ]

    # 5 lines x 2 tokens each = 10 tokens; chunk_size=6, overlap=2 -> step=4
    # Chunk 0: [0, 6) -> lines 1..3
    # Chunk 1: [4, 10) -> lines 3..5
    doc = "w1 w2\n\nw3 w4\nw5 w6\nw7 w8\nw9 w10"
    spans = simulate_chunk_boundaries(
        doc,
        chunk_size=6,
        chunk_overlap=2,
        start_line=1,
        encoder_loader=loader,
    )
    assert spans == [
        ChunkSpan(index=0, start_token=0, end_token=6, start_line=1, end_line=4),
        ChunkSpan(index=1, start_token=4, end_token=10, start_line=4, end_line=6),
    ]
