# CLI Interface Contract: Command-Line Tic-Tac-Toe

This feature has no network/API surface — its only external interface is
the terminal text protocol between the program and its two players. This
document is the contract for that protocol: exact prompts, inputs accepted,
and outputs produced, so behavior is verifiable independent of
implementation.

## Invocation

```text
$ uv run tictactoe
```

Starts a new Round immediately (no CLI flags/arguments required).

## Board display format

Displayed before the first move of a Round and after every subsequent
move (FR-002). Empty cells show their position number (1-9); occupied
cells show `X` or `O`.

```text
 1 | 2 | 3
---+---+---
 4 | 5 | 6
---+---+---
 7 | 8 | 9
```

Example mid-game (X at 1 and 5, O at 3):

```text
 X | 2 | O
---+---+---
 4 | X | 6
---+---+---
 7 | 8 | 9
```

## Move prompt

```text
Player X, choose a position (1-9), or 'q' to quit:
```

(`X` is replaced with `O` on Player O's turn — FR-003.)

**Accepted input** → **Response**:

| Input | Behavior |
|-------|----------|
| A digit `1`-`9` for an empty cell | Mark placed; board redisplayed; turn passes to the other player (FR-004). |
| `q` or `quit` (case-insensitive) | Program exits immediately. No winner/draw is announced (FR-011). |
| A digit `1`-`9` for an already-occupied cell | Prints `That position is already taken. Try again.`; same player re-prompted; board unchanged (FR-005, Edge Cases). |
| A number outside `1`-`9` | Prints `Please enter a number from 1 to 9.`; same player re-prompted (FR-005, Edge Cases). |
| Anything non-numeric (and not `q`/`quit`) | Prints `Please enter a number from 1 to 9, or 'q' to quit.`; same player re-prompted (FR-005, Edge Cases). |

## End-of-round messages

- **Win** (FR-006):

  ```text
  Player X wins!
  ```

- **Draw** (FR-007):

  ```text
  It's a draw!
  ```

## Replay prompt (FR-008)

Shown immediately after a win or draw message (not shown after quitting):

```text
Play again? (y/n):
```

| Input | Behavior |
|-------|----------|
| `y` or `yes` (case-insensitive) | Board resets; new Round starts with Player X (FR-009). |
| Anything else | Program exits (FR-010). |

## Exit codes

- Normal exit (quit command, or declining replay): exit code `0`.
- No non-zero exit codes are defined for this feature — invalid input is
  always recoverable and never crashes the program (SC-003).
