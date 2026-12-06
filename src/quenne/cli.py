"""QUENNE command-line interface."""

from __future__ import annotations

import typer
from rich import print

app = typer.Typer(help="QUENNE Physical AI CLI")
demo_app = typer.Typer(help="Run demos")
app.add_typer(demo_app, name="demo")


@app.command()
def version() -> None:
    """Print the QUENNE version."""
    from quenne import __version__

    print(f"quenne {__version__}")


@app.command()
def info() -> None:
    """Show runtime info."""
    from quenne.config import load_config

    cfg = load_config()
    print(cfg)


@demo_app.command("sim")
def demo_sim() -> None:
    """Run a headless dexterous manipulation demo in simulation."""
    from examples.sim_demo import run

    run()


@demo_app.command("safety")
def demo_safety() -> None:
    """Run a safety monitor demo."""
    from examples.safety_check import run

    run()


@app.command()
def serve() -> None:
    """Start the QUENNE runtime (placeholder)."""
    from quenne.os.runtime import Runtime

    Runtime().start()
