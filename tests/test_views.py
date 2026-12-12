def test_index_shows_both_teams(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b'data-team="red"' in response.data
    assert b'data-team="blue"' in response.data


def test_manual_goal(client, scoreboard):
    response = client.post("/teams/red/goal")
    assert response.status_code == 302
    assert scoreboard.snapshot() == {"red": 1, "blue": 0}


def test_undo(client, scoreboard):
    scoreboard.goal("blue")
    client.post("/teams/blue/undo")
    assert scoreboard.snapshot()["blue"] == 0


def test_reset(client, scoreboard):
    scoreboard.goal("red")
    client.post("/reset")
    assert scoreboard.snapshot() == {"red": 0, "blue": 0}


def test_unknown_team_returns_404(client):
    assert client.post("/teams/green/goal").status_code == 404
    assert client.post("/teams/green/undo").status_code == 404


def test_state_changing_routes_reject_get(client):
    assert client.get("/teams/red/goal").status_code == 405
    assert client.get("/reset").status_code == 405
