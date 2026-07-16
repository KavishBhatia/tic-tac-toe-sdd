from tictactoe.board import (
    WINNING_LINES,
    check_draw,
    check_win,
    is_valid_move,
    new_board,
)


def test_new_board_has_nine_empty_cells():
    board = new_board()
    assert len(board) == 9
    for cell in board:
        assert cell == " "


def test_check_win_detects_every_winning_line():
    for line in WINNING_LINES:
        board = new_board()
        for position in line:
            board[position] = "X"
        assert check_win(board, "X") is True


def test_check_win_returns_false_for_non_winning_board():
    board = new_board()
    board[0] = "X"
    board[1] = "O"
    board[2] = "X"
    assert check_win(board, "X") is False
    assert check_win(board, "O") is False


def test_check_win_only_matches_the_requested_mark():
    board = new_board()
    board[0] = "X"
    board[1] = "X"
    board[2] = "X"
    assert check_win(board, "X") is True
    assert check_win(board, "O") is False


def test_check_draw_is_true_for_full_board_with_no_winner():
    board = ["X", "O", "X", "X", "O", "O", "O", "X", "X"]
    assert check_draw(board) is True


def test_check_draw_is_false_for_full_board_with_a_winner():
    board = ["X", "X", "X", "O", "O", "X", "X", "O", "O"]
    assert check_draw(board) is False


def test_check_draw_is_false_for_partially_filled_board():
    board = new_board()
    board[0] = "X"
    assert check_draw(board) is False


def test_is_valid_move_rejects_an_occupied_cell():
    board = new_board()
    board[0] = "X"
    assert is_valid_move(board, 0) is False


def test_is_valid_move_rejects_position_below_range():
    board = new_board()
    assert is_valid_move(board, -1) is False


def test_is_valid_move_rejects_position_above_range():
    board = new_board()
    assert is_valid_move(board, 9) is False


def test_is_valid_move_accepts_an_empty_cell_in_range():
    board = new_board()
    assert is_valid_move(board, 0) is True
