"""Application configuration, overridable through environment variables."""

import os
import secrets
from types import MappingProxyType


class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", secrets.token_hex(32))

    # Physical (BOARD) pin of the IR sensor placed in each team's goal.
    # The order defines the left-to-right order on the scoreboard.
    SENSOR_PINS = MappingProxyType({"red": 8, "blue": 12})

    # Ignore further edges on the same sensor for this long after a goal.
    GOAL_BOUNCE_MS = int(os.environ.get("GOAL_BOUNCE_MS", "2000"))

    # Disable to run the web UI without touching the GPIO header.
    GPIO_ENABLED = os.environ.get("GPIO_ENABLED", "1") == "1"


class TestConfig(Config):
    TESTING = True
    SECRET_KEY = "test"
