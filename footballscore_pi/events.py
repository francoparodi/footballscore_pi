"""Socket.IO events pushed to the browser."""

from flask import current_app
from flask_socketio import emit

from footballscore_pi.extensions import socketio

SCORE_EVENT = "score"


def score_payload() -> dict[str, int]:
    """Return the current score, e.g. ``{"red": 2, "blue": 1}``."""
    return current_app.extensions["scoreboard"].snapshot()


def broadcast_score() -> None:
    """Send the current score to every connected client."""
    socketio.emit(SCORE_EVENT, score_payload())


@socketio.on("connect")
def on_connect() -> None:
    """Send the current score to a client as soon as it connects."""
    emit(SCORE_EVENT, score_payload())
