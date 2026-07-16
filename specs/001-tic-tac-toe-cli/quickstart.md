# Quickstart: Command-Line Tic-Tac-Toe

Manual validation guide for this feature. Use this to sanity-check the
game end-to-end after implementation; automated coverage lives in
`tests/` (see `research.md` §7).

## Prerequisites

- Python 3.13+ available
- [`uv`](https://docs.astral.sh/uv/) installed
- Dependencies synced: `uv sync`

## Run the game

```text
$ uv run tictactoe
```

## Run the automated tests

```text
$ uv run pytest
```

## Run lint/format checks (constitution gate)

```text
$ uv run ruff check .
$ uv run ruff format --check .
```

## Manual validation scenarios

Walk through each of these against the running game and confirm the
displayed output matches `contracts/cli-interface.md`.

1. **Win (spec US1)** — Play: X→1, O→4, X→2, O→5, X→3. Expect the board to
   show `X` across the top row and `Player X wins!` to print, then the
   round ends (no further move prompt).
2. **Draw (spec US2)** — Play a full board with no three-in-a-row, e.g.
   X→1, O→2, X→3, O→4, X→5, O→7, X→8, O→9... (adjust as needed while
   avoiding any line) so that all 9 cells fill with no winner. Expect
   `It's a draw!`.
3. **Occupied-cell rejection (spec US3, scenario 1)** — On any turn, enter
   a position already marked. Expect the "already taken" message, the
   board unchanged, and the same player re-prompted.
4. **Invalid input rejection (spec US3, scenario 2)** — Enter `0`, `10`,
   and a non-numeric value (e.g. `abc`) in turn. Expect the appropriate
   error message each time and the same player re-prompted, with no crash.
5. **Replay (spec US3, scenario 3)** — After any round ends, answer `y` to
   "Play again?". Expect a fresh, empty board and Player X prompted first.
6. **Decline replay (spec US3, scenario 4)** — After any round ends,
   answer `n` (or anything other than y/yes). Expect the program to exit.
7. **Quit mid-round (Edge Cases)** — During a round, enter `q`. Expect the
   program to exit immediately without any win/draw message.

If all seven scenarios behave as described, the feature satisfies
SC-001 through SC-004.
