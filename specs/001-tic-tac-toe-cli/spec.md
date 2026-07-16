# Feature Specification: Command-Line Tic-Tac-Toe

**Feature Branch**: `001-tic-tac-toe-cli`

**Created**: 2026-07-16

**Status**: Draft

**Input**: User description: "i want to build a simple tic-tac-toe game running on command line using python. But only using python basics which are loops, functions, lists and no AI or advanced python"

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Play a Full Game to a Win (Priority: P1)

Two players sit at the same computer and play a round of Tic-Tac-Toe by
taking turns typing where they want to place their mark. The game shows the
board after every move and announces a winner as soon as one is found.

**Why this priority**: This is the core game loop. Without it there is no
product — everything else is refinement around this single flow.

**Independent Test**: Start the game, have Player X and Player O alternate
entering positions until one player gets three marks in a row, and confirm
the game displays the final board and correctly announces that player as
the winner.

**Acceptance Scenarios**:

1. **Given** a new, empty board, **When** the game starts, **Then** the
   board is displayed empty and Player X is prompted to move first.
2. **Given** it is a player's turn, **When** they choose an empty position,
   **Then** their mark is placed there, the updated board is shown, and the
   turn passes to the other player.
3. **Given** a player has just placed a mark that completes three of their
   marks in a row, column, or diagonal, **When** that move is made,
   **Then** the game immediately ends, displays the final board, and
   announces that player as the winner.

---

### User Story 2 - Game Ends in a Draw (Priority: P2)

Two players fill the entire board without either one completing a line of
three, and the game correctly recognizes there is no possible winner and
ends the round as a draw instead of asking for further moves.

**Why this priority**: A tic-tac-toe implementation that cannot end
gracefully in a draw is broken for roughly half of realistic games;
required for the game to be considered correct.

**Independent Test**: Play out a sequence of moves that fills all nine
positions with no three-in-a-row for either player, and confirm the game
announces a draw and stops asking for moves.

**Acceptance Scenarios**:

1. **Given** the board has one empty position left and no player has three
   in a row, **When** the final position is filled, **Then** the game
   displays the full board and announces the round as a draw.

---

### User Story 3 - Recover from Mistakes and Play Again (Priority: P3)

A player mistypes their move (e.g., picks a position that is already taken,
or types something that isn't a valid position), and the game tells them
clearly what was wrong and lets them try again without crashing or skipping
a turn. After a round ends, the players are offered the choice to play
another round immediately.

**Why this priority**: Improves usability and session longevity but the
game is still playable end-to-end without it, so it is lower priority than
the core win/draw logic.

**Independent Test**: During a game, enter an already-occupied position and
then an out-of-range/non-numeric value, and confirm both are rejected with
a clear message and the same player is re-prompted without losing their
turn. After a round ends, confirm choosing to play again resets the board
and starts a new round.

**Acceptance Scenarios**:

1. **Given** it is a player's turn, **When** they choose a position that is
   already occupied, **Then** the game shows an error message and re-prompts
   the same player without changing the board.
2. **Given** it is a player's turn, **When** they enter a value that does
   not correspond to any board position, **Then** the game shows an error
   message and re-prompts the same player.
3. **Given** a round has just ended (win or draw), **When** the players are
   asked whether to play again and answer yes, **Then** the game resets to
   an empty board and starts a new round with Player X moving first.
4. **Given** a round has just ended, **When** the players answer no to
   playing again, **Then** the game exits.

---

### Edge Cases

- What happens when a player enters non-numeric or empty input for their
  move? The game MUST show an error and re-prompt without ending the game.
- What happens when a player tries to select a position outside the board
  (e.g., 0 or 10)? The game MUST show an error and re-prompt.
- What happens when a player selects a position that is already occupied?
  The game MUST show an error and re-prompt the same player.
- How does the game respond if a player wants to stop playing entirely
  mid-round? A designated quit command MUST end the program immediately
  without announcing a winner or draw.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: The game MUST represent the board as a 3x3 grid of nine
  positions, each of which is empty, marked with X, or marked with O.
- **FR-002**: The game MUST display the current state of the board, with
  clearly labeled positions, before the first move and after every
  subsequent move.
- **FR-003**: The game MUST support exactly two players, using the marks X
  and O, who alternate turns starting with Player X.
- **FR-004**: The game MUST let the current player choose one of the nine
  board positions to place their mark.
- **FR-005**: The game MUST reject a move if the chosen position is already
  occupied, is not a valid position, or is not understandable input, and
  MUST re-prompt the same player with a clear explanation instead of
  ending the round or skipping the turn.
- **FR-006**: The game MUST check after every move whether the player who
  just moved has three of their marks in a row, in a column, or along
  either diagonal, and MUST end the round immediately and announce that
  player as the winner when this occurs.
- **FR-007**: The game MUST end the round and announce a draw when all nine
  positions are filled and no player has achieved three in a row.
- **FR-008**: After a round ends (win or draw), the game MUST ask the
  players whether they want to play another round.
- **FR-009**: If the players choose to play again, the game MUST reset the
  board to empty and start a new round with Player X moving first.
- **FR-010**: If the players choose not to play again, the game MUST exit.
- **FR-011**: The game MUST provide a way for a player to quit the program
  at any time during input, without announcing a winner or draw.
- **FR-012**: The game MUST support only two human players taking turns at
  the same terminal; it MUST NOT include a computer/AI-controlled opponent
  or any automated move selection.

### Key Entities

- **Board**: The 3x3 grid of nine positions; tracks which of the nine
  positions are empty, marked X, or marked O.
- **Player**: One of the two participants, identified by their mark (X or
  O) and whose turn it currently is.
- **Round**: A single playthrough from an empty board to a win or draw
  outcome; can be followed by another Round if the players choose to
  continue.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Two first-time players can play a complete round from start
  to a win or draw outcome using only the on-screen prompts, with no
  external instructions needed.
- **SC-002**: All 8 possible winning lines (3 rows, 3 columns, 2 diagonals)
  are correctly detected and announced across test rounds covering each
  line.
- **SC-003**: 100% of invalid move attempts (occupied position, out-of-range
  input, non-numeric input) are rejected with a clear message and never
  crash the program or advance the turn.
- **SC-004**: Players can start a new round immediately after a previous one
  ends, without restarting the program, in a single confirmation step.

## Assumptions

- This is a two-human-player, same-terminal, turn-based game; there is no
  single-player mode and no computer-controlled opponent, per the request
  for a simple game with no AI.
- The board is the standard 3x3 Tic-Tac-Toe grid; no support for other grid
  sizes is required.
- No game state is saved between program runs; each program run starts with
  an empty board and ends when the players choose not to play again or quit.
- No scoring/statistics across multiple rounds (e.g., win tally) is required
  beyond announcing the outcome of the current round.
