"""Test the supplied game-module loader using direct checks."""

from games import load_game


def test_load_game_imports_existing_module():
    """Load an existing game and check its play function."""
    game = load_game("example_game")
    assert game.__name__ == "example_game"
    assert callable(game.play)


def test_load_game_raises_for_missing_module():
    """Check that a missing game raises ImportError."""
    raised_import_error = False
    try:
        load_game("no_such_game_module")
    except ImportError:
        raised_import_error = True
    assert raised_import_error is True
