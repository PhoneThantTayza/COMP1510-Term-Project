"""Test Rock Paper Scissors outcomes using direct assertions."""

from rock_paper_scissors import decide_win_lose_each_round


def test_player_wins():
    """Check all three winning combinations."""
    assert decide_win_lose_each_round("rock", "scissors") == "win"
    assert decide_win_lose_each_round("paper", "rock") == "win"
    assert decide_win_lose_each_round("scissors", "paper") == "win"


def test_player_loses():
    """Check all three losing combinations."""
    assert decide_win_lose_each_round("rock", "paper") == "lose"
    assert decide_win_lose_each_round("paper", "scissors") == "lose"
    assert decide_win_lose_each_round("scissors", "rock") == "lose"


def test_matching_choices_tie():
    """Check that matching choices always tie."""
    assert decide_win_lose_each_round("rock", "rock") == "tie"
    assert decide_win_lose_each_round("paper", "paper") == "tie"
    assert decide_win_lose_each_round("scissors", "scissors") == "tie"
