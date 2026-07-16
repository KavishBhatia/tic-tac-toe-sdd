# Phase 0 Research: Command-Line Tic-Tac-Toe

All items from the spec's Technical Context had reasonable defaults
identified during specification; this phase records and justifies those
decisions rather than resolving open `NEEDS CLARIFICATION` markers (there
are none).

## 1. Toolchain: Python version, dependency management, lint/format

- **Decision**: Python 3.13+, project managed with `uv` (`uv init`,
  `uv add --dev pytest ruff`, `uv run ...`), formatting/linting via `ruff`.
- **Rationale**: Directly mandated by constitution Principles I and II.
  `uv` gives a single fast, reproducible tool for venv + dependency
  management; `ruff` covers both PEP8 linting and formatting in one tool.
- **Alternatives considered**: `pip` + `venv` + `black`/`flake8` (rejected —
  constitution mandates `uv` and a single lint/format tool is simpler than
  two); `poetry` (rejected — constitution mandates `uv`).

## 2. Programming style: procedural vs. object-oriented

- **Decision**: Plain functions operating on a `list` board; no classes.
- **Rationale**: The user explicitly scoped this feature to "Python basics
  which are loops, functions, lists" and "no advanced python." A
  class-based `Board`/`Player`/`Game` design is idiomatic but goes beyond
  the requested basics.
- **Alternatives considered**: OOP model with `Board` and `Game` classes
  (rejected — conflicts with the explicit scope constraint, even though it
  would be a reasonable design for a larger version of this game).

## 3. Board representation

- **Decision**: A single flat `list` of 9 elements (indices 0-8), each
  holding `" "`, `"X"`, or `"O"`. Displayed to players as a numbered grid
  (positions 1-9) so a move is a single integer.
- **Rationale**: Satisfies FR-001/FR-004 with the simplest possible data
  structure and input format ("basics" = lists + simple indexing). A single
  integer input (1-9) is the least ambiguous move format for players and
  keeps input validation to one `int()` parse plus a range/occupancy check.
- **Alternatives considered**: Nested 3x3 list of lists with row/column
  input (rejected — same capability, more indexing complexity for both
  implementation and players, no added value for a 3x3 board).

## 4. Win and draw detection

- **Decision**: A hardcoded list of the 8 winning index triplets (3 rows, 3
  columns, 2 diagonals over the flat 9-element board); after each move, loop
  over that list and check if all 3 positions in any triplet match the
  mover's mark. Draw = no winner and no `" "` (empty) cells remain.
- **Rationale**: Directly satisfies FR-006/FR-007 and SC-002 using only
  loops and list indexing — no matrix libraries or clever tricks needed.
- **Alternatives considered**: Generating winning lines programmatically
  from row/column/diagonal formulas (rejected — a literal list of 8 triples
  is more readable and just as "basic" for a fixed 3x3 board).

## 5. Input handling and validation (FR-005, Edge Cases)

- **Decision**: Read raw text via `input()`; a designated quit keyword
  (`q`/`quit`) exits immediately (FR-011); otherwise attempt `int()`
  conversion inside a `try`/`except ValueError`, then check the value is in
  1-9 and the corresponding cell is empty. Any failure prints a specific
  error message and re-prompts the same player in a loop — the turn never
  advances on invalid input.
- **Rationale**: Meets FR-005, SC-003, and all four Edge Cases with plain
  control flow (`try`/`except`, `if`/`elif`, `while`) that stays within the
  "basics" constraint (basic error handling, not an "advanced" feature).
- **Alternatives considered**: Regex-based input parsing (rejected — regex
  is unnecessary complexity for validating a single digit and conflicts
  with "no advanced python").

## 6. Replay loop (FR-008-FR-010)

- **Decision**: The entry-point function runs the single-round game inside
  an outer `while True:` loop; after a round ends it prompts
  "Play again? (y/n)" and breaks out (exits) on anything other than an
  explicit `y`/`yes`.
- **Rationale**: Satisfies FR-008/FR-009/FR-010/SC-004 with a single outer
  loop around the existing round logic — no additional state machine
  needed.
- **Alternatives considered**: Recursive restart of the round function
  (rejected — a `while` loop is the more "basic" and idiomatic choice, and
  avoids recursion depth considerations entirely).

## 7. Testing strategy

- **Decision**: `pytest` unit tests for pure logic in `board.py` (win
  detection for all 8 lines, draw detection, move validity) with no I/O
  involved; `pytest` integration tests for `main.py` that monkeypatch
  `builtins.input` with a scripted sequence of moves and capture `stdout`
  to assert on displayed board/messages, covering each acceptance scenario
  in the spec (win, draw, invalid input recovery, replay, quit).
- **Rationale**: Keeps fast, deterministic unit tests for the win/draw
  rules (the part most worth covering thoroughly per SC-002) while still
  validating the full CLI flow end-to-end without a real terminal.
- **Alternatives considered**: Manual-only testing via `quickstart.md`
  (rejected as the sole method — spec calls for testable, unambiguous
  requirements, so automated coverage of win/draw/validation logic is
  included; the quickstart guide remains as a manual sanity-check
  complement, not a replacement).

## Outstanding NEEDS CLARIFICATION

None. All Technical Context fields were resolved above using defaults
consistent with the spec's Assumptions section and the project constitution.
