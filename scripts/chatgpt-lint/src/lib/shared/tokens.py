"""Token counting with tiktoken and deterministic pure-Python fallback."""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import TYPE_CHECKING, Protocol

import tiktoken

if TYPE_CHECKING:
    from collections.abc import Callable

DEFAULT_ENCODING = "o200k_base"
_FALLBACK_TOKEN_RE = re.compile(r"[A-Za-z0-9]+|[^\sA-Za-z0-9]+")


class TokenEncoder(Protocol):
    """Minimal protocol satisfied by ``tiktoken.Encoding`` instances."""

    def encode(
        self,
        text: str,
        *,
        disallowed_special: tuple[str, ...] = (),
    ) -> list[int]:
        """Encode ``text`` into integer token IDs."""
        ...


@dataclass(frozen=True, slots=True)
class TokenCountResult:
    """Result of token counting along with the backend used.

    Attributes:
        count: Total estimated or exact token count.
        backend: ``"tiktoken"`` or ``"fallback"``.
        encoding: Requested encoding name.
    """

    count: int
    backend: str
    encoding: str


@dataclass(frozen=True, slots=True)
class ChunkSpan:
    """Simulated mechanical File Search chunk span mapped to 1-based lines.

    Attributes:
        index: Zero-based chunk ordinal.
        start_token: Inclusive starting token offset.
        end_token: Exclusive ending token offset.
        start_line: 1-based first line intersecting the chunk.
        end_line: 1-based inclusive last line intersecting the chunk.
    """

    index: int
    start_token: int
    end_token: int
    start_line: int
    end_line: int


def count_tokens_fallback(text: str) -> int:
    """Estimate token count deterministically without external encodings.

    Approximates ``o200k_base`` BPE token density by collapsing consecutive
    punctuation runs, splitting long alphanumeric words (~8 characters per
    subword), and weighting punctuation runs to reflect BPE merges with
    adjacent whitespace and words.

    Args:
        text: Input string to measure.

    Returns:
        Non-negative deterministic token estimate.
    """
    word_tokens = 0
    punct_runs = 0
    for token in _FALLBACK_TOKEN_RE.findall(text):
        if token[0].isalnum():
            word_tokens += max(1, (len(token) + 7) // 8)
        else:
            punct_runs += 1
    return word_tokens + (punct_runs + 1) // 2


def _default_encoder_loader(encoding_name: str) -> TokenEncoder:
    """Load a ``tiktoken`` encoding by name."""
    return tiktoken.get_encoding(encoding_name)


def count_tokens(
    text: str,
    *,
    encoding: str = DEFAULT_ENCODING,
    allow_fallback: bool = True,
    force_fallback: bool = False,
    encoder_loader: Callable[[str], TokenEncoder] | None = None,
) -> TokenCountResult:
    """Count tokens using ``tiktoken`` with an optional pure-Python fallback.

    Args:
        text: Input text to tokenize.
        encoding: ``tiktoken`` encoding name (default ``"o200k_base"``).
        allow_fallback: Fall back to the deterministic estimator when loading
            ``tiktoken`` fails (for example, offline without cached BPE data).
        force_fallback: Bypass ``tiktoken`` and use the pure-Python estimator.
        encoder_loader: Optional injectable loader for deterministic testing.

    Returns:
        ``TokenCountResult`` recording count, backend, and encoding name.

    Raises:
        RuntimeError: When ``tiktoken`` fails to load and ``allow_fallback``
            is false.
    """
    if force_fallback:
        return TokenCountResult(
            count=count_tokens_fallback(text),
            backend="fallback",
            encoding=encoding,
        )

    loader = encoder_loader or _default_encoder_loader
    try:
        encoder = loader(encoding)
        tokens = encoder.encode(text, disallowed_special=())
    except (KeyError, ValueError, OSError, RuntimeError) as exc:
        if not allow_fallback:
            raise RuntimeError(
                f"Failed to load tiktoken encoding {encoding!r}: {exc}"
            ) from exc
        return TokenCountResult(
            count=count_tokens_fallback(text),
            backend="fallback",
            encoding=encoding,
        )

    return TokenCountResult(
        count=len(tokens),
        backend="tiktoken",
        encoding=encoding,
    )


def simulate_chunk_boundaries(
    text: str,
    *,
    chunk_size: int = 800,
    chunk_overlap: int = 400,
    start_line: int = 1,
    encoding: str = DEFAULT_ENCODING,
    force_fallback: bool = False,
    encoder_loader: Callable[[str], TokenEncoder] | None = None,
) -> list[ChunkSpan]:
    """Simulate fixed-size overlapping token chunks and map them to lines.

    Args:
        text: Markdown document text to chunk.
        chunk_size: Maximum token size per chunk (must be > 0).
        chunk_overlap: Overlap in tokens between consecutive chunks
            (must satisfy ``0 <= chunk_overlap < chunk_size``).
        start_line: 1-based line number of the first line in ``text``.
        encoding: ``tiktoken`` encoding name.
        force_fallback: Force the pure-Python fallback counter.
        encoder_loader: Optional injectable encoder loader for tests.

    Returns:
        Ordered list of ``ChunkSpan`` objects covering all non-empty tokens.

    Raises:
        ValueError: If ``chunk_size`` or ``chunk_overlap`` bounds are invalid.
    """
    if chunk_size <= 0:
        raise ValueError(f"chunk_size must be > 0, got {chunk_size}.")
    if chunk_overlap < 0 or chunk_overlap >= chunk_size:
        raise ValueError(
            "chunk_overlap must satisfy 0 <= chunk_overlap < chunk_size, "
            f"got overlap={chunk_overlap}, chunk_size={chunk_size}."
        )

    lines = text.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    last_offset = len(lines) - 1
    line_ranges: list[tuple[int, int, int]] = []
    cursor = 0
    for offset, line in enumerate(lines):
        line_no = start_line + offset
        line_text = f"{line}\n" if offset < last_offset else line
        line_tokens = count_tokens(
            line_text,
            encoding=encoding,
            force_fallback=force_fallback,
            encoder_loader=encoder_loader,
        ).count
        line_ranges.append((line_no, cursor, cursor + line_tokens))
        cursor += line_tokens

    total_tokens = cursor
    if total_tokens == 0:
        return []

    step = chunk_size - chunk_overlap
    spans: list[ChunkSpan] = []
    chunk_start = 0
    chunk_idx = 0

    while True:
        chunk_end = min(chunk_start + chunk_size, total_tokens)
        overlapping_lines = [
            line_no
            for line_no, line_start, line_end in line_ranges
            if line_end > line_start
            and line_start < chunk_end
            and line_end > chunk_start
        ]
        spans.append(
            ChunkSpan(
                index=chunk_idx,
                start_token=chunk_start,
                end_token=chunk_end,
                start_line=overlapping_lines[0],
                end_line=overlapping_lines[-1],
            )
        )
        if chunk_end >= total_tokens:
            break
        chunk_start += step
        chunk_idx += 1

    return spans
