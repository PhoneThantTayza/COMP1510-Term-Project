"""Test Tic-Tac-Toe functions using direct assertions."""

from tic_tac_toe import (
    computer_choice,
    create_arr,
    diagonal_align,
    find_number,
    horizontal_align,
    int_in_arr,
    is_valid_position,
    show_result,
    vertical_align,
)


def test_create_arr():
    """Number positions in row order."""
    assert create_arr(3, 3) == [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    assert create_arr(1, 1) == [[1]]
    assert create_arr(2, 3) == [[1, 2, 3], [4, 5, 6]]


def test_find_number_replaces_available_position():
    """Replace a numbered cell with the chosen symbol."""
    board = create_arr(3, 3)
    assert find_number(board, 5, "X") == [[1, 2, 3], [4, "X", 6], [7, 8, 9]]
    assert board[1][1] == "X"


def test_find_number_does_not_replace_occupied_position():
    """An occupied cell cannot be replaced using its former number."""
    board = [[1, 2, 3], [4, "X", 6], [7, 8, 9]]
    assert find_number(board, 5, "O") == [[1, 2, 3], [4, "X", 6], [7, 8, 9]]


def test_is_valid_position():
    """Accept available cells and reject occupied or out-of-range numbers."""
    board = [[1, 2, 3], [4, "X", 6], [7, 8, 9]]
    assert is_valid_position(board, 1) is True
    assert is_valid_position(board, 9) is True
    assert is_valid_position(board, 5) is False
    assert is_valid_position(board, 0) is False
    assert is_valid_position(board, -1) is False
    assert is_valid_position(board, 10) is False


def test_int_in_arr():
    """Detect available cells on empty, almost-full, and full boards."""
    assert int_in_arr(create_arr(3, 3)) is True
    assert int_in_arr([["X", "O", "X"], ["O", "X", "O"], ["O", "X", 9]]) is True
    assert int_in_arr([["X", "O", "X"], ["O", "X", "O"], ["O", "X", "O"]]) is False
    assert int_in_arr([]) is False


def test_horizontal_align_finds_winning_row():
    """Return the winning row number, starting from one."""
    board = [[1, 2, 3], ["X", "X", "X"], [7, 8, 9]]
    assert horizontal_align(board, "X", 3) == (True, 2)
    assert horizontal_align(board, "O", 3) == (False, 0)


def test_horizontal_align_rejects_incomplete_row():
    """Two matching symbols are not a three-symbol win."""
    board = [["X", "X", 3], [4, 5, 6], [7, 8, 9]]
    assert horizontal_align(board, "X", 3) == (False, 0)


def test_vertical_align_finds_winning_column():
    """Return the winning column number, starting from one."""
    board = [[1, 2, "O"], [4, 5, "O"], [7, 8, "O"]]
    assert vertical_align(board, "O", 3) == (True, 3)
    assert vertical_align(board, "X", 3) == (False, 0)


def test_vertical_align_rejects_incomplete_column():
    """Two matching symbols are not a three-symbol win."""
    board = [["X", 2, 3], ["X", 5, 6], [7, 8, 9]]
    assert vertical_align(board, "X", 3) == (False, 0)


def test_diagonal_align_finds_main_diagonal():
    """Recognize a complete top-left to bottom-right diagonal."""
    board = [["X", 2, 3], [4, "X", 6], [7, 8, "X"]]
    assert diagonal_align(board, "X", 3) == (True, "main")


def test_diagonal_align_finds_opposite_diagonal():
    """Recognize a complete top-right to bottom-left diagonal."""
    board = [[1, 2, "O"], [4, "O", 6], ["O", 8, 9]]
    assert diagonal_align(board, "O", 3) == (True, "opposite")


def test_diagonal_align_rejects_incomplete_diagonal():
    """Two matching symbols are not a three-symbol diagonal win."""
    board = [["X", 2, 3], [4, "X", 6], [7, 8, 9]]
    assert diagonal_align(board, "X", 3) == (False, "")


def test_computer_choice_uses_available_positions():
    """The computer must choose an available numbered cell."""
    board = [["X", "O", "X"], ["O", 5, "X"], [7, "X", "O"]]
    assert computer_choice(board) in (5, 7)
    assert board == [["X", "O", "X"], ["O", 5, "X"], [7, "X", "O"]]


def test_computer_choice_selects_last_available_position():
    """A board with only one available cell has only one possible move."""
    board = [["X", "O", "X"], ["O", "X", "O"], ["O", "X", 9]]
    assert computer_choice(board) == 9


def test_show_result_returns_two_for_user_win():
    """Award two points when the user wins."""
    assert show_result("X", "X", (True, 1), (False, 0), (False, "")) == 2


def test_show_result_returns_zero_for_computer_win():
    """Award zero points when the computer wins."""
    assert show_result("O", "X", (False, 0), (False, 0), (True, "main")) == 0
