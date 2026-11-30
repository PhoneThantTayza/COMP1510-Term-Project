"""Test Hangman functions using direct assertions."""

from hangman import create_blanks, reveal_letter, words_by_difficulty


def test_words_by_difficulty_filters_records():
    """Check that each difficulty returns only its matching words."""
    records = [
        {"word": "apple", "difficulty": "easy"},
        {"word": "banana", "difficulty": "medium"},
        {"word": "abalone", "difficulty": "hard"},
    ]
    assert words_by_difficulty("easy", records) == ["apple"]
    assert words_by_difficulty("medium", records) == ["banana"]
    assert words_by_difficulty("hard", records) == ["abalone"]


def test_words_by_difficulty_handles_no_matches():
    """Return an empty list when no words match."""
    assert words_by_difficulty("easy", []) == []
    records = [{"word": "banana", "difficulty": "medium"}]
    assert words_by_difficulty("easy", records) == []


def test_create_blanks():
    """Check blanks for empty, single-letter, and longer words."""
    assert create_blanks("") == []
    assert create_blanks("a") == [" -"]
    assert create_blanks("apple") == [" -", " -", " -", " -", " -"]


def test_reveal_letter():
    """Reveal a matching letter in its position."""
    board = create_blanks("apple")
    reveal_letter("apple", board, "a")
    assert board == ["a", " -", " -", " -", " -"]


def test_reveal_letter_reveals_one_occurrence_per_guess():
    """Check the intentional rule that repeats require separate guesses."""
    board = create_blanks("apple")
    reveal_letter("apple", board, "p")
    assert board == [" -", "p", " -", " -", " -"]
    reveal_letter("apple", board, "p")
    assert board == [" -", "p", "p", " -", " -"]
    reveal_letter("apple", board, "p")
    assert board == [" -", "p", "p", " -", " -"]


def test_reveal_letter_leaves_board_when_letter_is_absent():
    """A wrong letter must not reveal any position."""
    board = create_blanks("apple")
    reveal_letter("apple", board, "x")
    assert board == [" -", " -", " -", " -", " -"]
