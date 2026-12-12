from footballscore_pi import gpio_stub


def _last_score(socket_client):
    events = [e for e in socket_client.get_received() if e["name"] == "score"]
    assert events, "no 'score' event received"
    return events[-1]["args"][0]


def test_connect_sends_current_score(socket_client):
    assert _last_score(socket_client) == {"red": 0, "blue": 0}


def test_manual_goal_is_broadcast(client, socket_client):
    socket_client.get_received()
    client.post("/teams/blue/goal")
    assert _last_score(socket_client) == {"red": 0, "blue": 1}


def test_sensor_goal_is_broadcast(app, socket_client):
    socket_client.get_received()
    app.extensions["goal_sensors"].start()

    gpio_stub.simulate_edge(8)

    assert _last_score(socket_client) == {"red": 1, "blue": 0}
