"""HTTP routes: the scoreboard page and the manual correction endpoints."""

from flask import Blueprint, abort, current_app, redirect, render_template, url_for

from footballscore_pi.events import broadcast_score
from footballscore_pi.scoreboard import UnknownTeamError

bp = Blueprint("views", __name__)


def _scoreboard():
    return current_app.extensions["scoreboard"]


@bp.get("/")
def index():
    return render_template("index.html", score=_scoreboard().snapshot())


@bp.post("/teams/<team>/goal")
def goal(team: str):
    try:
        _scoreboard().goal(team)
    except UnknownTeamError:
        abort(404)
    broadcast_score()
    return redirect(url_for("views.index"))


@bp.post("/teams/<team>/undo")
def undo(team: str):
    try:
        _scoreboard().undo(team)
    except UnknownTeamError:
        abort(404)
    broadcast_score()
    return redirect(url_for("views.index"))


@bp.post("/reset")
def reset():
    _scoreboard().reset()
    broadcast_score()
    return redirect(url_for("views.index"))
