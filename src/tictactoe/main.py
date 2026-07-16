from tictactoe.board import apply_move, check_draw, check_win, new_board
from tictactoe.cli import display_board, prompt_move, prompt_play_again


def play_round():
    board = new_board()
    current_mark = "X"

    display_board(board)

    while True:
        position = prompt_move(board, current_mark)
        if position == "quit":
            return "quit"

        apply_move(board, position, current_mark)
        display_board(board)

        if check_win(board, current_mark):
            print(f"Player {current_mark} wins!")
            return "won"

        if check_draw(board):
            print("It's a draw!")
            return "draw"

        current_mark = "O" if current_mark == "X" else "X"


def main():
    while True:
        status = play_round()
        if status == "quit":
            return

        if not prompt_play_again():
            return
