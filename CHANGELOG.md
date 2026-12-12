# Changelog

All notable changes to this project are documented in this file.
The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/)
and the project adheres to [Semantic Versioning](https://semver.org/).

## [1.0.0] - 2026-12-12

### Added
- `Scoreboard`: thread-safe score keeping shared by the sensor callback thread
  and the web server threads.
- `GoalSensorMonitor`: GPIO setup isolated from the web layer, started once by
  the application factory and released on exit.
- In-memory `RPi.GPIO` stub so the app runs and is tested on any machine.
- Test suite (pytest) covering the scoreboard, routes, Socket.IO events and
  simulated goals.
- Tooling: `pyproject.toml`, Ruff (lint and format), pre-commit hooks,
  EditorConfig, GitHub Actions CI and Dependabot.

### Changed
- Package renamed from `flaskr` to `footballscore_pi`.
- Scores are identified by team (`red`, `blue`) instead of raw pin numbers;
  the pin of each sensor is configuration.
- Upgraded to Flask 3 and Flask-SocketIO 5; dropped eventlet in favour of the
  threading async mode, served by gunicorn's `gthread` worker.
- Goals are pushed directly from the sensor callback instead of being polled
  by a background thread every second.
- State-changing endpoints now require `POST`; unknown teams return `404`.
- Front end migrated to Bootstrap 5 and the Socket.IO 4 client; the score is
  rendered server-side on first load and scales with the viewport.
- Scores can no longer go below zero.

### Removed
- `fake-rpi` dependency and unused pinned packages (numpy, pylint, ...).

## [0.1.0] - 2020-06-25

### Added
- First version: two TCRT5000 goal sensors, live scoreboard over WebSocket and
  manual score correction.

[1.0.0]: https://github.com/francoparodi/footballscore_pi/compare/v0.1.0...v1.0.0
[0.1.0]: https://github.com/francoparodi/footballscore_pi/releases/tag/v0.1.0
