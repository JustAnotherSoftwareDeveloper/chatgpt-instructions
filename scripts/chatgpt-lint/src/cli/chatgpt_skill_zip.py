"""Thin Click CLI entry point for ``chatgpt-skill-zip``."""

from __future__ import annotations

import json
from pathlib import Path
from typing import TYPE_CHECKING

import click

from lib.chatgpt_skills import (
    SkillDiscoveryError,
    SkillPackagingError,
    package_skills,
)
from lib.shared import (
    ExitCode,
    Severity,
    determine_exit_code,
    diagnostic_to_dict,
    format_diagnostics_text,
)

if TYPE_CHECKING:
    from lib.chatgpt_skills import PackagedSkill
    from lib.shared import Diagnostic


def _format_package_json(
    packaged: list[PackagedSkill],
    diagnostics: list[Diagnostic],
) -> str:
    """Render packaging results and diagnostics as deterministic JSON."""
    error_count = sum(1 for item in diagnostics if item.severity is Severity.ERROR)
    warning_count = len(diagnostics) - error_count
    payload = {
        "summary": {
            "archives": len(packaged),
            "errors": error_count,
            "warnings": warning_count,
        },
        "archives": [
            {
                "skill": item.skill_name,
                "archive": item.archive_path.as_posix(),
                "files": item.file_count,
                "uncompressed_bytes": item.uncompressed_bytes,
                "archive_bytes": item.archive_bytes,
            }
            for item in packaged
        ],
        "diagnostics": [diagnostic_to_dict(item) for item in diagnostics],
    }
    return json.dumps(payload, indent=2, ensure_ascii=False)


def _format_archive_line(item: PackagedSkill) -> str:
    """Format one human-readable line summarizing a packaged archive."""
    noun = "file" if item.file_count == 1 else "files"
    return (
        f"{item.archive_path.as_posix()} "
        f"({item.file_count} {noun}, {item.archive_bytes} bytes)"
    )


@click.command(
    name="chatgpt-skill-zip",
    context_settings={"help_option_names": ["-h", "--help"]},
)
@click.argument("path", type=click.Path(path_type=Path))
@click.option(
    "-o",
    "--output-dir",
    type=click.Path(path_type=Path),
    default=Path("dist"),
    show_default=True,
    help="Destination directory where <skill-name>.zip archives are written.",
)
@click.option(
    "--strict",
    is_flag=True,
    default=False,
    help="Treat validation warnings as failures and abort packaging (exit 1).",
)
@click.option(
    "--no-validate",
    "skip_validation",
    is_flag=True,
    default=False,
    help="Skip chatgpt-skill-check validation prior to packaging.",
)
@click.option(
    "--json",
    "output_json",
    is_flag=True,
    default=False,
    help="Emit deterministic JSON packaging results and diagnostics to stdout.",
)
@click.pass_context
def main(
    ctx: click.Context,
    path: Path,
    *,
    output_dir: Path,
    strict: bool,
    skip_validation: bool,
    output_json: bool,
) -> None:
    """Package one Global ChatGPT Skill directory or a parent skills/ directory.

    Each archive contains a single top-level <skill-name>/ directory ready for
    upload to ChatGPT Skills.

    Examples:
        chatgpt-skill-zip skills/
        chatgpt-skill-zip skills/retrospective -o dist
        chatgpt-skill-zip skills/ --strict --json
    """
    try:
        packaged, diagnostics = package_skills(
            path,
            output_dir,
            validate=not skip_validation,
            strict=strict,
        )
    except (SkillDiscoveryError, SkillPackagingError) as exc:
        click.echo(f"Error: {exc}", err=True)
        ctx.exit(int(ExitCode.INVALID_INPUT))

    exit_code = (
        ExitCode.OK
        if skip_validation
        else determine_exit_code(diagnostics, strict=strict)
    )

    if output_json:
        click.echo(_format_package_json(packaged, diagnostics))
    else:
        rendered = format_diagnostics_text(diagnostics)
        if rendered:
            click.echo(rendered, err=True)
        for item in packaged:
            click.echo(_format_archive_line(item))

    ctx.exit(int(exit_code))
