"""Thin Click CLI entry point for ``chatgpt-skill-check``."""

from __future__ import annotations

from pathlib import Path

import click

from lib.chatgpt_skills import SkillDiscoveryError, validate_skills
from lib.shared import (
    ExitCode,
    determine_exit_code,
    format_diagnostics_json,
    format_diagnostics_text,
)


@click.command(
    name="chatgpt-skill-check",
    context_settings={"help_option_names": ["-h", "--help"]},
)
@click.argument("path", type=click.Path(path_type=Path))
@click.option(
    "--json",
    "output_json",
    is_flag=True,
    default=False,
    help="Emit deterministic JSON diagnostics to stdout.",
)
@click.option(
    "--strict",
    is_flag=True,
    default=False,
    help="Treat warnings as validation failures (exit 1).",
)
@click.pass_context
def main(
    ctx: click.Context,
    path: Path,
    *,
    output_json: bool,
    strict: bool,
) -> None:
    """Validate one Global ChatGPT Skill directory or a parent skills/ directory.

    Examples:
        chatgpt-skill-check skills/
        chatgpt-skill-check skills/csv-cleaner --json
        chatgpt-skill-check skills/csv-cleaner --strict
    """
    try:
        diagnostics = validate_skills(path)
    except SkillDiscoveryError as exc:
        click.echo(f"Error: {exc}", err=True)
        ctx.exit(int(ExitCode.INVALID_INPUT))

    if output_json:
        click.echo(format_diagnostics_json(diagnostics))
    else:
        rendered = format_diagnostics_text(diagnostics)
        if rendered:
            click.echo(rendered)

    exit_code = determine_exit_code(diagnostics, strict=strict)
    ctx.exit(int(exit_code))
