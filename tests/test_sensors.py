from footballscore_pi import gpio_stub
from footballscore_pi.scoreboard import Scoreboard
from footballscore_pi.sensors import GoalSensorMonitor

PINS = {"red": 8, "blue": 12}


def test_edge_on_a_sensor_scores_for_its_team():
    gpio_stub.cleanup()
    board = Scoreboard(PINS)
    notifications = []
    monitor = GoalSensorMonitor(board, PINS, lambda: notifications.append(1))

    monitor.start()
    monitor.start()  # idempotent
    gpio_stub.simulate_edge(12)

    assert board.snapshot() == {"red": 0, "blue": 1}
    assert notifications == [1]
    assert gpio_stub.getmode() == gpio_stub.BOARD
    assert set(gpio_stub._callbacks) == {8, 12}


def test_stop_releases_pins():
    gpio_stub.cleanup()
    monitor = GoalSensorMonitor(Scoreboard(PINS), PINS, lambda: None)
    monitor.start()
    monitor.stop()

    assert not monitor.started
    assert gpio_stub._callbacks == {}
    monitor.stop()  # stopping twice is harmless
