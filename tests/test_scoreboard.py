"""Test scoreboard persistence using temporary files and assertions."""

from pathlib import Path
from tempfile import TemporaryDirectory

from scoreboard import load_scoreboard, save_scoreboard


def test_load_scoreboard_round_trip():
    """Load the same records that were saved."""
    with TemporaryDirectory() as directory:
        target = Path(directory) / "board.json"
        scoreboard = {"example_game": [{"player": "Sam", "score": 40}]}
        save_scoreboard(scoreboard, str(target))
        assert load_scoreboard(str(target)) == scoreboard


def test_load_scoreboard_survives_a_broken_file():
    """Return an empty scoreboard for malformed JSON."""
    with TemporaryDirectory() as directory:
        target = Path(directory) / "broken.json"
        target.write_text("{not json at all", encoding="utf-8")
        assert load_scoreboard(str(target)) == {}


def test_load_scoreboard_survives_a_missing_file():
    """Start with an empty scoreboard when no saved file exists."""
    with TemporaryDirectory() as directory:
        target = Path(directory) / "missing.json"
        assert load_scoreboard(str(target)) == {}


def test_load_scoreboard_rejects_non_dictionary_json():
    """Valid JSON must still contain a dictionary."""
    with TemporaryDirectory() as directory:
        target = Path(directory) / "wrong_shape.json"
        for contents in ("[]", "null", "42", '"text"'):
            target.write_text(contents, encoding="utf-8")
            assert load_scoreboard(str(target)) == {}
