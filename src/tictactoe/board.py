EMPTY = " "


def new_board():
    return [EMPTY] * 9


def is_valid_move(board, position):
    if position < 0 or position > 8:
        return False
    return board[position] == EMPTY


def apply_move(board, position, mark):
    board[position] = mark


WINNING_LINES = [
    (0, 1, 2),
    (3, 4, 5),
    (6, 7, 8),
    (0, 3, 6),
    (1, 4, 7),
    (2, 5, 8),
    (0, 4, 8),
    (2, 4, 6),
]


def check_win(board, mark):
    for line in WINNING_LINES:
        first_position, second_position, third_position = line
        if (
            board[first_position] == mark
            and board[second_position] == mark
            and board[third_position] == mark
        ):
            return True
    return False


def check_draw(board):
    if EMPTY in board:
        return False
    if check_win(board, "X") or check_win(board, "O"):
        return False
    return True
