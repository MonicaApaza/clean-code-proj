import click
from .refactorer import refactor_code


@click.command()
@click.argument("input_file", type=click.Path(exists=True))
@click.option("--output", "-o", default=None, help="Save result to file")
@click.option("--show-analysis", is_flag=True, help="Print full reasoning")
def main(input_file, output, show_analysis):
    """Clean Code Bot — Refactors dirty code using AI + SOLID principles."""

    click.echo(f" Reading {input_file}...")

    with open(input_file, "r") as f:
        raw_code = f.read()

    click.echo(" Analyzing and refactoring...")

    try:
        result = refactor_code(raw_code, output_path=output)
    except ValueError as e:
        click.secho(f" Security error: {e}", fg="red")
        raise SystemExit(1)

    if show_analysis:
        click.echo(result)
    else:
        # gets the code from the output
        click.echo(result)

    if output:
        click.secho(f" Saved to {output}", fg="green")
