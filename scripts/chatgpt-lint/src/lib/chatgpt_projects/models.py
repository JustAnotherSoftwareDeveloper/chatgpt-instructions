"""Domain models, configuration, and errors for ChatGPT Project validation."""

from __future__ import annotations

from dataclasses import dataclass
from enum import StrEnum
from types import MappingProxyType
from typing import TYPE_CHECKING

from lib.shared import DEFAULT_ENCODING

if TYPE_CHECKING:
    from collections.abc import Callable, Mapping
    from pathlib import Path

    from lib.shared import MarkdownDocument, TokenEncoder


class PlanTier(StrEnum):
    """ChatGPT subscription tier governing Project uploaded file caps."""

    FREE = "free"
    PLUS = "plus"
    PRO = "pro"


PLAN_FILE_CAPS: Mapping[PlanTier, int] = MappingProxyType(
    {
        PlanTier.FREE: 5,
        PlanTier.PLUS: 25,
        PlanTier.PRO: 40,
    }
)

DEFAULT_MAX_MAIN_CHARS = 8000
MAIN_WARN_RATIO = 0.875
PLAN_CAP_WARN_RATIO = 0.8
DEFAULT_CHUNK_SIZE = 800
DEFAULT_CHUNK_OVERLAP = 400
DEFAULT_NGRAM_SIZE = 8
DEFAULT_MAX_NEGATION_DENSITY = 1.5
DEFAULT_MIN_NEGATION_COUNT = 3


class ProjectDiscoveryError(ValueError):
    """Raised when a CLI target path cannot be inspected as project directory."""


@dataclass(frozen=True, slots=True)
class ProjectCheckConfig:
    """Immutable configuration controlling ChatGPT Project validation thresholds.

    Attributes:
        plan: ChatGPT subscription tier for project file count limits.
        max_main_chars: Maximum allowed ``MAIN.md`` character count.
        chunk_size: Token window size for simulated File Search chunking.
        chunk_overlap: Token overlap between consecutive simulated chunks.
        token_encoding: ``tiktoken`` encoding name used for token counts.
        force_token_fallback: Bypass ``tiktoken`` and use pure-Python counting.
        encoder_loader: Optional injectable token encoder loader for tests.
        ngram_size: Word n-gram length for cross-file prose duplication checks.
        max_negation_density: Warning threshold for behavioral negations per
            100 prose words.
        min_negation_count: Minimum behavioral negations required before a
            density warning is emitted.
    """

    plan: PlanTier = PlanTier.PLUS
    max_main_chars: int = DEFAULT_MAX_MAIN_CHARS
    chunk_size: int = DEFAULT_CHUNK_SIZE
    chunk_overlap: int = DEFAULT_CHUNK_OVERLAP
    token_encoding: str = DEFAULT_ENCODING
    force_token_fallback: bool = False
    encoder_loader: Callable[[str], TokenEncoder] | None = None
    ngram_size: int = DEFAULT_NGRAM_SIZE
    max_negation_density: float = DEFAULT_MAX_NEGATION_DENSITY
    min_negation_count: int = DEFAULT_MIN_NEGATION_COUNT

    def __post_init__(self) -> None:
        """Validate configuration bounds on construction."""
        if self.max_main_chars <= 0:
            raise ValueError(f"max_main_chars must be > 0, got {self.max_main_chars}.")
        if self.chunk_size <= 0:
            raise ValueError(f"chunk_size must be > 0, got {self.chunk_size}.")
        if self.chunk_overlap < 0 or self.chunk_overlap >= self.chunk_size:
            raise ValueError(
                "chunk_overlap must satisfy 0 <= chunk_overlap < chunk_size, "
                f"got overlap={self.chunk_overlap}, chunk_size={self.chunk_size}."
            )
        if self.ngram_size < 1:
            raise ValueError(f"ngram_size must be >= 1, got {self.ngram_size}.")
        if self.max_negation_density <= 0:
            raise ValueError(
                f"max_negation_density must be > 0, got {self.max_negation_density}."
            )
        if self.min_negation_count < 1:
            raise ValueError(
                f"min_negation_count must be >= 1, got {self.min_negation_count}."
            )


@dataclass(frozen=True, slots=True)
class ProjectDocument:
    """Loaded top-level Markdown file belonging to a ChatGPT Project.

    Attributes:
        name: File basename such as ``"MAIN.md"`` or ``"write-recipe.md"``.
        path: Absolute filesystem path to the file.
        display_path: Deterministic POSIX display path for diagnostics.
        text: Raw UTF-8 text content of the file.
        markdown: Parsed structural ``MarkdownDocument`` view.
    """

    name: str
    path: Path
    display_path: str
    text: str
    markdown: MarkdownDocument
