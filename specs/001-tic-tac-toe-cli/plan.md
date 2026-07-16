# Implementation Plan: Command-Line Tic-Tac-Toe

**Branch**: `001-tic-tac-toe-cli` | **Date**: 2026-07-16 | **Spec**: [spec.md](./spec.md)

**Input**: Feature specification from `/specs/001-tic-tac-toe-cli/spec.md`

## Summary

A two-human-player Tic-Tac-Toe game that runs entirely in the terminal.
Players alternate typing a position (1-9) on a numbered 3x3 grid; the game
displays the board after every move, detects wins/draws, rejects invalid
input without ending the round, and offers to start another round when one
ends. Implemented as plain Python functions operating on lists — no classes,
no third-party game logic, no computer-controlled opponent — per the
project's "Python basics only" requirement (loops, functions, lists).

## Technical Context

**Language/Version**: Python 3.13+ (per constitution Principle I)

**Primary Dependencies**: None at runtime — standard library only
(`input()`/`print()`). Dev-only: `pytest` (tests), `ruff` (lint/format per
constitution Principle II).

**Storage**: N/A — no persistence between runs (per spec Assumptions)

**Testing**: `pytest`, run via `uv run pytest`

**Target Platform**: Any terminal/OS with Python 3.13+ (Linux, macOS,
Windows)

**Project Type**: Single project — command-line tool

**Performance Goals**: N/A — turn-based, human-paced text I/O; no
throughput/latency targets beyond "feels instant" for a single local process

**Constraints**: Implementation MUST use only basic procedural Python —
`def` functions, `for`/`while` loops, `if`/`elif`/`else`, and `list`s as the
core data structure. No classes/OOP, no comprehensions-as-cleverness,
decorators, generators, regex, or third-party packages for game logic. No
computer/AI opponent (FR-012).

**Scale/Scope**: Single local user session at a time; 9-cell board; ~3-5
small modules; no concurrency.

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

| Principle | Requirement | Plan compliance |
|-----------|-------------|------------------|
| I. Python Version & Dependency Management | Python ≥3.13, `uv`-only, deps in `pyproject.toml` + committed `uv.lock` | Project scaffolded with `uv init`; `pyproject.toml` sets `requires-python = ">=3.13"`; `uv.lock` committed. No `pip`/`poetry`/`conda` used. |
| II. PEP8 Code Style | Code MUST pass an automated formatter/linter before merge | `ruff` added as a dev dependency via `uv`; `ruff check` and `ruff format --check` are part of the task/verification flow before merge. |
| III. Feature-Branch Workflow (NON-NEGOTIABLE) | No direct commits to `main`; work on a feature branch | All plan/implementation work happens on the existing `001-tic-tac-toe-cli` branch, merged via PR. |

**Result**: PASS — no violations, no entries needed in Complexity Tracking.

## Project Structure

### Documentation (this feature)

```text
specs/001-tic-tac-toe-cli/
├── plan.md              # This file (/speckit-plan command output)
├── research.md          # Phase 0 output (/speckit-plan command)
├── data-model.md        # Phase 1 output (/speckit-plan command)
├── quickstart.md        # Phase 1 output (/speckit-plan command)
├── contracts/           # Phase 1 output (/speckit-plan command)
│   └── cli-interface.md
└── tasks.md             # Phase 2 output (/speckit-tasks command - NOT created by /speckit-plan)
```

### Source Code (repository root)

```text
pyproject.toml
uv.lock

src/
└── tictactoe/
    ├── __init__.py
    ├── board.py       # board list helpers: new board, win check, draw check, formatting
    ├── cli.py         # I/O: display board, prompt for a move, prompt to play again, messages
    └── main.py        # game loop: wires board + cli together, turn alternation, entry point

tests/
├── unit/
│   ├── test_board.py     # win detection (all 8 lines), draw detection, validity checks
│   └── test_cli.py       # input parsing/validation helpers (non-interactive parts)
└── integration/
    └── test_game_flow.py # simulated full rounds via stubbed input(): win, draw, invalid input, replay, quit
```

**Structure Decision**: Single project (Option 1 from the template). This is
a small, single-purpose CLI tool with no frontend/backend split and no
mobile target, so `src/tictactoe/` + `tests/` at the repository root is the
simplest structure that satisfies the constitution's tooling requirements
and keeps game logic (`board.py`), I/O (`cli.py`), and orchestration
(`main.py`) separated enough to unit-test win/draw logic without needing a
real terminal.

## Complexity Tracking

*No entries — Constitution Check passed with no violations.*
