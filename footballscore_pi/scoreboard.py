"""Thread-safe score keeping for a two-team match."""

from __future__ import annotations

import threading
from collections.abc import Iterable


class UnknownTeamError(KeyError):
    """Raised when a team that is not playing is requested."""


class Scoreboard:
    """Keep the number of goals scored by each team.

    Goals are recorded both by the sensor callback thread (owned by
    ``RPi.GPIO``) and by web requests, so every access is guarded by a lock.
    """

    def __init__(self, teams: Iterable[str]) -> None:
        self._goals: dict[str, int] = dict.fromkeys(teams, 0)
        self._lock = threading.Lock()

    @property
    def teams(self) -> tuple[str, ...]:
        return tuple(self._goals)

    def goal(self, team: str) -> int:
        """Record a goal for ``team`` and return its new score."""
        return self._add(team, 1)

    def undo(self, team: str) -> int:
        """Remove a goal from ``team`` (never below zero) and return its new score."""
        return self._add(team, -1)

    def reset(self) -> None:
        """Start a new match."""
        with self._lock:
            for team in self._goals:
                self._goals[team] = 0

    def snapshot(self) -> dict[str, int]:
        """Return a copy of the current score."""
        with self._lock:
            return dict(self._goals)

    def _add(self, team: str, delta: int) -> int:
        with self._lock:
            if team not in self._goals:
                raise UnknownTeamError(team)
            self._goals[team] = max(0, self._goals[team] + delta)
            return self._goals[team]
