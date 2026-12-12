"""Detect goals with TCRT5000 infrared sensors placed inside each goal."""

from __future__ import annotations

import logging
from collections.abc import Callable, Mapping

from footballscore_pi.hardware import GPIO
from footballscore_pi.scoreboard import Scoreboard

logger = logging.getLogger(__name__)


class GoalSensorMonitor:
    """Turn sensor edges into goals and notify a listener.

    The digital output of the TCRT5000 module goes high when the ball passes
    in front of the sensor, producing a rising edge. A long bounce time keeps
    a slowly rolling ball from being counted twice.
    """

    def __init__(
        self,
        scoreboard: Scoreboard,
        pins: Mapping[str, int],
        on_change: Callable[[], None],
        bounce_ms: int = 2000,
    ) -> None:
        self._scoreboard = scoreboard
        self._team_by_pin = {pin: team for team, pin in pins.items()}
        self._on_change = on_change
        self._bounce_ms = bounce_ms
        self._started = False

    @property
    def started(self) -> bool:
        return self._started

    def start(self) -> None:
        """Configure the sensor pins and register the edge callbacks (idempotent)."""
        if self._started:
            return
        GPIO.setwarnings(False)
        GPIO.setmode(GPIO.BOARD)
        for pin in self._team_by_pin:
            GPIO.setup(pin, GPIO.IN, pull_up_down=GPIO.PUD_DOWN)
            GPIO.add_event_detect(
                pin, GPIO.RISING, callback=self._handle_edge, bouncetime=self._bounce_ms
            )
        self._started = True
        logger.info("Goal sensors ready: %s", self._team_by_pin)

    def stop(self) -> None:
        """Release the GPIO pins."""
        if not self._started:
            return
        GPIO.cleanup()
        self._started = False

    def _handle_edge(self, pin: int) -> None:
        # Runs on the RPi.GPIO event thread.
        team = self._team_by_pin[pin]
        score = self._scoreboard.goal(team)
        logger.info("Goal for %s (%s)", team, score)
        self._on_change()
