from tictactoe.board import is_valid_move


def prompt_move(board, mark):
    while True:
        raw_input_value = input(
            f"Player {mark}, choose a position (1-9), or 'q' to quit: "
        )
        normalized_input = raw_input_value.strip().lower()
        if normalized_input in ("q", "quit"):
            return "quit"

        try:
            position = int(raw_input_value) - 1
        except ValueError:
            print("Please enter a number from 1 to 9, or 'q' to quit.")
            continue

        if position < 0 or position > 8:
            print("Please enter a number from 1 to 9.")
            continue

        if not is_valid_move(board, position):
            print("That position is already taken. Try again.")
            continue

        return position


def prompt_play_again():
    answer = input("Play again? (y/n): ").strip().lower()
    return answer in ("y", "yes")


def display_board(board):
    row_separator = "---+---+---"
    row_labels = []
    for position in range(9):
        cell = board[position]
        if cell == " ":
            row_labels.append(str(position + 1))
        else:
            row_labels.append(cell)

    print(f" {row_labels[0]} | {row_labels[1]} | {row_labels[2]}")
    print(row_separator)
    print(f" {row_labels[3]} | {row_labels[4]} | {row_labels[5]}")
    print(row_separator)
    print(f" {row_labels[6]} | {row_labels[7]} | {row_labels[8]}")
