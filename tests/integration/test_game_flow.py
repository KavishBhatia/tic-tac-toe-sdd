from tictactoe.main import main, play_round


def make_stub_input(moves):
    remaining = list(moves)

    def stub_input(prompt=""):
        return remaining.pop(0)

    return stub_input


def test_play_round_announces_the_winner(monkeypatch, capsys):
    # X -> 1, O -> 4, X -> 2, O -> 5, X -> 3 completes the top row for X.
    monkeypatch.setattr("builtins.input", make_stub_input(["1", "4", "2", "5", "3"]))

    play_round()

    output = capsys.readouterr().out
    assert "Player X wins!" in output


def test_play_round_announces_a_draw(monkeypatch, capsys):
    # Fills the board as X O X / X O O / O X X with no three-in-a-row.
    moves = ["1", "2", "3", "5", "4", "6", "8", "7", "9"]
    monkeypatch.setattr("builtins.input", make_stub_input(moves))

    play_round()

    output = capsys.readouterr().out
    assert "It's a draw!" in output
    assert "wins!" not in output


def test_play_round_rejects_occupied_cell_and_continues(monkeypatch, capsys):
    # O's first attempt (position 1) is already taken by X; O retries at 4.
    moves = ["1", "1", "4", "2", "5", "3"]
    monkeypatch.setattr("builtins.input", make_stub_input(moves))

    play_round()

    output = capsys.readouterr().out
    assert "That position is already taken. Try again." in output
    assert "Player X wins!" in output


def test_play_round_rejects_out_of_range_and_non_numeric_input(monkeypatch, capsys):
    moves = ["0", "10", "abc", "1", "4", "2", "5", "3"]
    monkeypatch.setattr("builtins.input", make_stub_input(moves))

    play_round()

    output = capsys.readouterr().out
    assert "Please enter a number from 1 to 9." in output
    assert "Please enter a number from 1 to 9, or 'q' to quit." in output
    assert "Player X wins!" in output


def test_play_round_quits_immediately_without_win_or_draw_message(monkeypatch, capsys):
    monkeypatch.setattr("builtins.input", make_stub_input(["q"]))

    status = play_round()

    output = capsys.readouterr().out
    assert status == "quit"
    assert "wins!" not in output
    assert "draw" not in output


def test_play_round_quits_on_the_word_quit_case_insensitively(monkeypatch):
    monkeypatch.setattr("builtins.input", make_stub_input(["QUIT"]))

    status = play_round()

    assert status == "quit"


def test_main_restarts_a_new_round_when_player_replays(monkeypatch, capsys):
    # Round 1: X wins. Then "y" to replay. Round 2: X wins again.
    moves = ["1", "4", "2", "5", "3", "y", "1", "4", "2", "5", "3", "n"]
    monkeypatch.setattr("builtins.input", make_stub_input(moves))

    main()

    output = capsys.readouterr().out
    assert output.count("Player X wins!") == 2


def test_main_exits_when_player_declines_replay(monkeypatch, capsys):
    moves = ["1", "4", "2", "5", "3", "n"]
    monkeypatch.setattr("builtins.input", make_stub_input(moves))

    main()

    output = capsys.readouterr().out
    assert output.count("Player X wins!") == 1
