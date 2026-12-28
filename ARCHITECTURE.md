# Papilio CLI architecture

Register commands, render terminal output and connect optional Typer and Dishka integrations.

## Package boundary

The repository builds `papilio_cli` from the directory of the same name at the repository root. Start at [the public API](papilio_cli/__init__.py).

The package groups its public code under `banner`, `commands`, `dependencies`, `interaction`, `logs`, `output`, `terminal`.

This package has no runtime dependency on another Papilio project.
