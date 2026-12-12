"""FootballScore Pi: a live table football scoreboard driven by IR goal sensors."""

from __future__ import annotations

import atexit

from flask import Flask

# `events` registers its Socket.IO handlers on import; it must be imported
# before `socketio.init_app` so they are attached to every app instance.
from footballscore_pi import events, views
from footballscore_pi.config import Config
from footballscore_pi.extensions import socketio
from footballscore_pi.scoreboard import Scoreboard
from footballscore_pi.sensors import GoalSensorMonitor

__version__ = "1.0.0"


def create_app(config: type[Config] = Config) -> Flask:
    """Application factory."""
    app = Flask(__name__)
    app.config.from_object(config)

    socketio.init_app(app)

    pins = app.config["SENSOR_PINS"]
    scoreboard = Scoreboard(pins)
    app.extensions["scoreboard"] = scoreboard
    app.register_blueprint(views.bp)

    def notify_clients() -> None:
        # Sensor callbacks run outside any Flask context.
        with app.app_context():
            events.broadcast_score()

    monitor = GoalSensorMonitor(scoreboard, pins, notify_clients, app.config["GOAL_BOUNCE_MS"])
    app.extensions["goal_sensors"] = monitor
    if app.config["GPIO_ENABLED"]:
        monitor.start()
        atexit.register(monitor.stop)

    return app
