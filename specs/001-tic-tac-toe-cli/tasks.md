---

description: "Task list template for feature implementation"
---

# Tasks: Command-Line Tic-Tac-Toe

**Input**: Design documents from `/specs/001-tic-tac-toe-cli/`

**Prerequisites**: plan.md, spec.md, research.md, data-model.md, contracts/cli-interface.md, quickstart.md

**Tests**: Included. The implementation plan (`research.md` §7) commits to
automated `pytest` coverage for win/draw logic and full CLI flows, so test
tasks are generated alongside implementation tasks.

**Organization**: Tasks are grouped by user story to enable independent
implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

## Path Conventions

Single project (per plan.md): `src/tictactoe/`, `tests/unit/`,
`tests/integration/` at repository root.

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization per plan.md and constitution Principles I/II

- [X] T001 Create project directory structure per plan.md: `src/tictactoe/`, `tests/unit/`, `tests/integration/`
- [X] T002 Initialize uv-managed project: run `uv init` at repo root as needed and set `pyproject.toml` with `requires-python = ">=3.13"`, project name `tictactoe`, and `[project.scripts]` entry `tictactoe = "tictactoe.main:main"`
- [X] T003 Add dev dependencies and configure tooling: `uv add --dev pytest ruff`; add `ruff` `target-version`/`line-length` settings and `[tool.pytest.ini_options]` `testpaths = ["tests"]` in `pyproject.toml`

**Checkpoint**: `uv sync`, `uv run ruff check .`, and `uv run pytest` all run (with no tests yet) without configuration errors.

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core board data structure, win detection, and board rendering shared by every user story

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [X] T004 [P] Create `src/tictactoe/__init__.py` package marker
- [X] T005 [P] Implement board primitives in `src/tictactoe/board.py`: `new_board()` (returns a 9-element list of `" "`), `is_valid_move(board, position)`, `apply_move(board, position, mark)` — per `data-model.md` Board entity
- [X] T006 Implement `WINNING_LINES` constant (the 8 index triplets) and `check_win(board, mark)` in `src/tictactoe/board.py` — per `data-model.md` Winning Lines and `research.md` §4 (depends on T005, same file)
- [X] T007 [P] Implement `display_board(board)` in `src/tictactoe/cli.py` matching the board format in `contracts/cli-interface.md`

**Checkpoint**: `board.py` and `cli.py` have unit-testable functions for board state, win checks, and rendering; no game loop yet.

---

## Phase 3: User Story 1 - Play a Full Game to a Win (Priority: P1) 🎯 MVP

**Goal**: Two players can alternate turns entering valid moves and the game correctly ends by announcing a winner.

**Independent Test**: Run the game and play X→1, O→4, X→2, O→5, X→3; confirm the board displays correctly after each move and `Player X wins!` is printed.

### Tests for User Story 1

- [X] T008 [P] [US1] Unit tests for `check_win` covering all 8 winning lines (rows, columns, diagonals) and a non-winning board in `tests/unit/test_board.py`
- [X] T009 [P] [US1] Integration test simulating the win sequence (X→1, O→4, X→2, O→5, X→3) via a stubbed `input()`, asserting the win message appears in `tests/integration/test_game_flow.py`

### Implementation for User Story 1

- [X] T010 [US1] Implement `prompt_move(board, mark)` in `src/tictactoe/cli.py`: read input, parse as an integer position 1-9, and re-prompt on non-numeric, out-of-range, or occupied input using a generic error message (baseline for FR-004/FR-005; refined per-case messages come in US3)
- [X] T011 [US1] Implement `play_round()` in `src/tictactoe/main.py`: create a new board, alternate `"X"`/`"O"` starting with `"X"`, call `display_board`, `prompt_move`, `apply_move`, and `check_win` after each move, and print the winner + final board when `check_win` succeeds (FR-002, FR-003, FR-006)
- [X] T012 [US1] Implement `main()` entry point in `src/tictactoe/main.py` that calls `play_round()` once; verify `uv run tictactoe` starts a playable round

**Checkpoint**: User Story 1 is fully playable end-to-end for a win, independently of draw/replay/quit handling.

---

## Phase 4: User Story 2 - Game Ends in a Draw (Priority: P2)

**Goal**: A full board with no winner correctly ends the round as a draw instead of crashing or hanging.

**Independent Test**: Play a sequence that fills all 9 positions with no three-in-a-row; confirm the game prints `It's a draw!` instead of continuing to prompt for moves.

### Tests for User Story 2

- [X] T013 [P] [US2] Unit tests for `check_draw`: full board with no winner returns `True`; full board with a winner returns `False`; partially-filled board returns `False` in `tests/unit/test_board.py`
- [X] T014 [P] [US2] Integration test simulating a full, winner-less board via stubbed `input()`, asserting the draw message appears in `tests/integration/test_game_flow.py`

### Implementation for User Story 2

- [X] T015 [US2] Implement `check_draw(board)` in `src/tictactoe/board.py` (FR-007, depends on T005/T006 in the same file)
- [X] T016 [US2] Update `play_round()` in `src/tictactoe/main.py` to call `check_draw` after each move (when `check_win` did not find a winner) and print the draw message + final board, ending the round (FR-007)

**Checkpoint**: User Stories 1 AND 2 both work — rounds end correctly on either a win or a draw.

---

## Phase 5: User Story 3 - Recover from Mistakes and Play Again (Priority: P3)

**Goal**: Invalid input is rejected with clear, specific messages without losing a turn; players can quit at any time; players can replay without restarting the program.

**Independent Test**: During a round, enter an occupied position, then an out-of-range value, then a non-numeric value — confirm each produces a specific error and re-prompts the same player. Enter `q` mid-round and confirm immediate exit with no win/draw message. After a round ends, answer `y` to replay (confirm a fresh board starts with Player X) and, in a separate run, answer `n` (confirm the program exits).

### Tests for User Story 3

- [X] T017 [P] [US3] Unit tests for `is_valid_move` edge cases (occupied cell, position 0, position 10) in `tests/unit/test_board.py`
- [X] T018 [US3] Integration test: occupied-cell entry followed by a valid move — assert the specific "already taken" message from `contracts/cli-interface.md` appears and the same player's move is the one that lands, in `tests/integration/test_game_flow.py`
- [X] T019 [US3] Integration test: out-of-range (`0`, `10`) and non-numeric (`abc`) entries — assert the specific error messages from `contracts/cli-interface.md` appear and no turn is skipped, in `tests/integration/test_game_flow.py`
- [X] T020 [US3] Integration test: entering `q` (and `quit`) mid-round exits immediately with no win/draw message printed, in `tests/integration/test_game_flow.py`
- [X] T021 [US3] Integration test: replaying after a round (`y` → new empty board, Player X first) and declining a replay (`n` → program exits), in `tests/integration/test_game_flow.py`

### Implementation for User Story 3

- [X] T022 [US3] Enhance `prompt_move` in `src/tictactoe/cli.py` with the distinct messages from `contracts/cli-interface.md` for occupied vs. out-of-range vs. non-numeric input, and recognize `q`/`quit` (case-insensitive) as a quit signal (FR-005, FR-011, Edge Cases)
- [X] T023 [US3] Update `play_round()` in `src/tictactoe/main.py` to detect the quit signal from `prompt_move` and return/exit immediately without printing a winner or draw message (FR-011)
- [X] T024 [US3] Implement `prompt_play_again()` in `src/tictactoe/cli.py` per the replay prompt in `contracts/cli-interface.md` (FR-008)
- [X] T025 [US3] Update `main()` in `src/tictactoe/main.py` to wrap `play_round()` in a loop using `prompt_play_again()`, calling `new_board()` and restarting with `"X"` on `y`/`yes`, and exiting otherwise (FR-009, FR-010)

**Checkpoint**: All user stories are independently functional; every acceptance scenario in `spec.md` is implemented.

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Constitution compliance and final validation across all user stories

- [X] T026 [P] Run `uv run ruff check .` and `uv run ruff format .`, fixing any violations (constitution Principle II)
- [X] T027 Run `uv run pytest` and confirm all unit and integration tests pass
- [X] T028 Walk through all 7 manual validation scenarios in `quickstart.md` against the running game and confirm outputs match `contracts/cli-interface.md`
- [X] T029 Confirm `uv.lock` is present and committed per constitution Principle I; run `git status` to verify only intended files are staged before committing

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies — start immediately
- **Foundational (Phase 2)**: Depends on Setup completion — BLOCKS all user stories
- **User Story 1 (Phase 3)**: Depends on Foundational completion — no dependency on US2/US3
- **User Story 2 (Phase 4)**: Depends on Foundational completion; extends `play_round()` from US1 (T016 edits the function T011 created) — implement after US1
- **User Story 3 (Phase 5)**: Depends on Foundational completion; extends `prompt_move()` and `main()`/`play_round()` from US1/US2 — implement after US1 (and after US2 if both are in scope for a release)
- **Polish (Phase 6)**: Depends on all desired user stories being complete

### Within Each User Story

- Tests are written and expected to fail before their corresponding implementation tasks
- Board/data logic (`board.py`) before game-loop wiring (`main.py`)
- Core round logic before entry-point/replay wiring

### Parallel Opportunities

- T004, T005, T007 (Phase 2 — different files) can run in parallel
- T008 and T009 (Phase 3 tests — different files) can run in parallel
- T013 and T014 (Phase 4 tests — different files) can run in parallel
- T017 (Phase 5 unit test, different file) can run in parallel with T018-T021, though T018-T021 share one file and must run sequentially against each other
- T026 (lint/format) can run in parallel with T027 (test run)

---

## Parallel Example: Phase 2 (Foundational)

```bash
# Launch foundational tasks in different files together:
Task: "Create src/tictactoe/__init__.py package marker"
Task: "Implement new_board/is_valid_move/apply_move in src/tictactoe/board.py"
Task: "Implement display_board(board) in src/tictactoe/cli.py"
```

## Parallel Example: User Story 1 Tests

```bash
Task: "Unit tests for check_win in tests/unit/test_board.py"
Task: "Integration test for the win sequence in tests/integration/test_game_flow.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Play a full round to a win via `uv run tictactoe`
5. This is a playable, demonstrable MVP even without draw/replay/quit handling

### Incremental Delivery

1. Setup + Foundational → base ready
2. Add User Story 1 → validate independently → MVP playable to a win
3. Add User Story 2 → validate independently → rounds also end correctly in a draw
4. Add User Story 3 → validate independently → invalid input, quit, and replay all work
5. Phase 6 Polish → lint/format clean, full test suite green, manual quickstart walkthrough confirmed

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Verify tests fail before implementing the corresponding behavior
- Commit after each task or logical group, on the `001-tic-tac-toe-cli` branch (constitution Principle III — never commit directly to `main`)
- Stop at any checkpoint to validate a story independently
