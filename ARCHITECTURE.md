# Papilio CLI architecture

Register commands, render terminal output and connect optional Typer and Dishka integrations.

## Usage boundary

Use Terminal for output. Register async commands on Typer when you need dependency injection. Help and version output open no application scope.

## Package boundary

The repository builds `papilio_cli` from the directory of the same name at the repository root. Start at [the public API](papilio_cli/__init__.py).

The package groups its public code under `banner`, `commands`, `interaction`, `logs`, `output`, `terminal`.

This package has no runtime dependency on another Papilio project.

## Command registration

`Commands` owns the command registry. Typer receives the command signature and the Dishka adapter binds the injection plan during registration. Help and version output require no application scope. A command opens its own scope, invokes the callback and closes the scope before reporting a handled error on stderr. Terminal output and logging can be used without installing the command adapters.
