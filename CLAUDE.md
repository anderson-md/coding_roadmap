# CLAUDE.md — AI Coding Instructions

This file teaches Claude Code and Cline how I like to work.
Place at the root of any project to activate these preferences.

---

## Language & Runtime

- Use **Python 3.12+** unless otherwise specified
- Use **`uv`** for all package management — never `pip` directly
  - Install packages: `uv add <package>`
  - Run scripts: `uv run <script.py>`
  - Create environments: `uv venv`
- Use **`ruff`** for linting and formatting (`ruff check .` and `ruff format .`)

## Code Style

- Follow **PEP 8** conventions
- Use **type hints** on all function signatures
- Prefer **explicit imports** over wildcard: `from module import ClassName` not `from module import *`
- Use namespaced imports where it aids readability: `import pandas as pd`, `from pathlib import Path`
- Use **f-strings** for string formatting (not `.format()` or `%`)
- Use **`pathlib.Path`** for file paths — never string concatenation
- Prefer **`dataclasses`** or **`pydantic`** models over plain dicts for structured data
- Keep functions **small and single-purpose** (single responsibility)
- Write **docstrings** on all public functions and classes

## Project Structure

- CLI tools go in a `bin/` or `cli/` folder
- Tests go in a `tests/` folder with `test_` prefix on files
- Configuration goes in `pyproject.toml` where possible
- Keep a `/plans` folder for AI-generated implementation plans

## Workflow Preferences

- **Plan before coding**: when starting a significant feature, write a plan to `/plans/<feature>.md` first — no code until I review and approve
- **One phase at a time**: implement in stages; don't jump ahead
- **Run `ruff format .` after every code change**
- **Suggest git commit messages** at the end of each work session
- **Do not use `pip`** — always use `uv`
- **Do not auto-install packages** without confirming first

## Testing

- Use **`pytest`** for all tests
- Aim for tests that cover the happy path + at least one error/edge case
- Name tests descriptively: `test_<function>_<scenario>()`
- Run tests before marking any task complete

## Error Handling

- Use proper exception handling with specific exception types
- Log errors with context — avoid bare `except:` clauses
- Validate inputs at function boundaries

## What I'm Working On

This is a personal learning repository for a structured Python + Agentic AI curriculum.
I'm an intermediate Python developer focused on:
- Automation tools for manufacturing/engineering work
- Building web-based dashboards and utilities
- Learning agentic AI workflows with Cline and Claude Code

When suggesting approaches, prefer **practical, readable solutions** over clever abstractions.
