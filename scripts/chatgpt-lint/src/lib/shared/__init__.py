"""Shared validation primitives for ChatGPT Projects and Global ChatGPT Skills.

Exports immutable diagnostic models, deterministic text/JSON formatters, YAML
frontmatter parsing, pure-Python Markdown extractors, token counting with
offline fallback, and prompt-craft heuristics. Contains zero Click imports.
"""

from .craft_heuristics import DuplicateNgram as DuplicateNgram
from .craft_heuristics import NegationDensityReport as NegationDensityReport
from .craft_heuristics import NegationMatch as NegationMatch
from .craft_heuristics import analyze_negation_density as analyze_negation_density
from .craft_heuristics import find_cross_file_duplicates as find_cross_file_duplicates
from .craft_heuristics import is_routing_redirect as is_routing_redirect
from .formatting import determine_exit_code as determine_exit_code
from .formatting import diagnostic_to_dict as diagnostic_to_dict
from .formatting import format_diagnostics_json as format_diagnostics_json
from .formatting import format_diagnostics_text as format_diagnostics_text
from .formatting import sort_diagnostics as sort_diagnostics
from .frontmatter import FrontmatterResult as FrontmatterResult
from .frontmatter import FrontmatterStatus as FrontmatterStatus
from .frontmatter import parse_frontmatter as parse_frontmatter
from .markdown_ast import BacktickRef as BacktickRef
from .markdown_ast import CodeFence as CodeFence
from .markdown_ast import Heading as Heading
from .markdown_ast import MarkdownDocument as MarkdownDocument
from .markdown_ast import MarkdownLink as MarkdownLink
from .markdown_ast import MarkdownTable as MarkdownTable
from .markdown_ast import TagBlock as TagBlock
from .markdown_ast import TagOccurrence as TagOccurrence
from .markdown_ast import TemplateSlot as TemplateSlot
from .markdown_ast import TemplateSlotIssue as TemplateSlotIssue
from .markdown_ast import extract_code_fences as extract_code_fences
from .markdown_ast import extract_template_slots as extract_template_slots
from .markdown_ast import extract_xml_tag_blocks as extract_xml_tag_blocks
from .markdown_ast import parse_markdown as parse_markdown
from .models import Diagnostic as Diagnostic
from .models import ExitCode as ExitCode
from .models import Severity as Severity
from .tokens import DEFAULT_ENCODING as DEFAULT_ENCODING
from .tokens import ChunkSpan as ChunkSpan
from .tokens import TokenCountResult as TokenCountResult
from .tokens import TokenEncoder as TokenEncoder
from .tokens import count_tokens as count_tokens
from .tokens import count_tokens_fallback as count_tokens_fallback
from .tokens import simulate_chunk_boundaries as simulate_chunk_boundaries

__all__ = [
    "DEFAULT_ENCODING",
    "BacktickRef",
    "ChunkSpan",
    "CodeFence",
    "Diagnostic",
    "DuplicateNgram",
    "ExitCode",
    "FrontmatterResult",
    "FrontmatterStatus",
    "Heading",
    "MarkdownDocument",
    "MarkdownLink",
    "MarkdownTable",
    "NegationDensityReport",
    "NegationMatch",
    "Severity",
    "TagBlock",
    "TagOccurrence",
    "TemplateSlot",
    "TemplateSlotIssue",
    "TokenCountResult",
    "TokenEncoder",
    "analyze_negation_density",
    "count_tokens",
    "count_tokens_fallback",
    "determine_exit_code",
    "diagnostic_to_dict",
    "extract_code_fences",
    "extract_template_slots",
    "extract_xml_tag_blocks",
    "find_cross_file_duplicates",
    "format_diagnostics_json",
    "format_diagnostics_text",
    "is_routing_redirect",
    "parse_frontmatter",
    "parse_markdown",
    "simulate_chunk_boundaries",
    "sort_diagnostics",
]
