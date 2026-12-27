"""Thin Click CLI entry point for ``chatgpt-project-check``."""

from __future__ import annotations

from pathlib import Path

import click

from lib.chatgpt_projects import (
    DEFAULT_MAX_MAIN_CHARS,
    PlanTier,
    ProjectCheckConfig,
    ProjectDiscoveryError,
    validate_projects,
)
from lib.shared import (
    ExitCode,
    determine_exit_code,
    format_diagnostics_json,
    format_diagnostics_text,
)


def _validate_positive_int(
    _ctx: click.Context,
    _param: click.Parameter,
    value: int,
) -> int:
    """Ensure integer CLI threshold options are strictly positive."""
    if value <= 0:
        raise click.BadParameter("Must be a positive integer.")
    return value


@click.command(
    name="chatgpt-project-check",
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
@click.option(
    "--plan",
    type=click.Choice([tier.value for tier in PlanTier], case_sensitive=False),
    default=PlanTier.PLUS.value,
    show_default=True,
    help="ChatGPT plan tier governing project file limits.",
)
@click.option(
    "--max-main-chars",
    type=int,
    default=DEFAULT_MAX_MAIN_CHARS,
    show_default=True,
    callback=_validate_positive_int,
    help="Maximum allowed character length for MAIN.md.",
)
@click.pass_context
def main(
    ctx: click.Context,
    path: Path,
    *,
    output_json: bool,
    strict: bool,
    plan: str,
    max_main_chars: int,
) -> None:
    """Validate one ChatGPT Project directory or a parent projects/ directory.

    Examples:
        chatgpt-project-check projects/
        chatgpt-project-check projects/recipes --json
        chatgpt-project-check projects/shopping --strict --plan free
    """
    config = ProjectCheckConfig(
        plan=PlanTier(plan.lower()),
        max_main_chars=max_main_chars,
    )
    try:
        diagnostics = validate_projects(path, config=config)
    except ProjectDiscoveryError as exc:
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
