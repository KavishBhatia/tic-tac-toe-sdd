# Data Model: Command-Line Tic-Tac-Toe

Derived from the spec's Key Entities section. All entities are represented
with plain `list`/`str`/`bool` values — no custom classes — per the
project's basics-only constraint.

## Board

Represents the 3x3 grid as a flat `list` of 9 cells.

| Field | Type | Description |
|-------|------|--------------|
| cells | `list[str]` (length 9) | Index 0-8 maps to displayed positions 1-9 (index 0 = position 1, ... index 8 = position 9). Each element is `" "` (empty), `"X"`, or `"O"`. |

**Validation rules**:
- A move targeting index `i` is valid only if `0 <= i <= 8` and
  `cells[i] == " "` (FR-004, FR-005).
- The board is full when no element equals `" "` (used for draw detection,
  FR-007).

**State transitions**:
- `new board` → all 9 cells `" "` (start of a Round, FR-009).
- `cells[i] == " "` → `cells[i] == mark` when a valid move is applied
  (FR-004).
- Board state does not change on an invalid/rejected move (FR-005).

## Mark

The value a Player places on the board.

| Value | Meaning |
|-------|---------|
| `"X"` | Player X's mark; always moves first in a Round (FR-003). |
| `"O"` | Player O's mark. |

## Player (turn state)

Not a stored entity with identity beyond its mark — represented as "whose
turn it is now," a single variable holding the current `Mark` (`"X"` or
`"O"`) that flips after every valid move (FR-003).

## Round

The lifecycle of one playthrough from an empty Board to an outcome.

| Field | Type | Description |
|-------|------|--------------|
| board | Board | The 9-cell grid for this round. |
| current_mark | `str` (`"X"` \| `"O"`) | Whose turn it is. |
| status | `str` (`"in_progress"` \| `"won"` \| `"draw"` \| `"quit"`) | Outcome state driving whether the round continues, and what message is shown at the end. |
| winner | `str` \| `None` | Set to the winning `Mark` when `status == "won"`; `None` otherwise. |

**State transitions**:

```text
in_progress --(valid move completes a winning line)--> won (winner = mover's mark)
in_progress --(valid move fills the last empty cell, no winning line)--> draw
in_progress --(player enters the quit command)--> quit
in_progress --(valid move, no win/draw yet)--> in_progress (turn flips)
```

A new Round always starts in `in_progress` with an empty Board and
`current_mark = "X"` (FR-009).

## Winning Lines (static reference data)

A fixed list of the 8 index triplets over `Board.cells` that constitute a
win, used by the win-check logic (see `research.md` §4):

```text
rows:      (0,1,2) (3,4,5) (6,7,8)
columns:   (0,3,6) (1,4,7) (2,5,8)
diagonals: (0,4,8) (2,4,6)
```
