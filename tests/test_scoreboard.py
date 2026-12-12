import threading

import pytest

from footballscore_pi.scoreboard import Scoreboard, UnknownTeamError


def test_new_match_is_nil_nil():
    assert Scoreboard(["red", "blue"]).snapshot() == {"red": 0, "blue": 0}


def test_goal_and_undo():
    board = Scoreboard(["red", "blue"])
    assert board.goal("red") == 1
    assert board.goal("red") == 2
    assert board.undo("red") == 1
    assert board.snapshot() == {"red": 1, "blue": 0}


def test_score_never_goes_below_zero():
    assert Scoreboard(["red"]).undo("red") == 0


def test_reset():
    board = Scoreboard(["red", "blue"])
    board.goal("red")
    board.goal("blue")
    board.reset()
    assert board.snapshot() == {"red": 0, "blue": 0}


def test_unknown_team():
    with pytest.raises(UnknownTeamError):
        Scoreboard(["red"]).goal("green")


def test_teams_keep_their_order():
    assert Scoreboard(["red", "blue"]).teams == ("red", "blue")


def test_concurrent_goals_are_not_lost():
    board = Scoreboard(["red"])

    def score_many():
        for _ in range(1000):
            board.goal("red")

    threads = [threading.Thread(target=score_many) for _ in range(8)]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    assert board.snapshot() == {"red": 8000}
