# FootballScore Pi

[![CI](https://github.com/francoparodi/footballscore_pi/actions/workflows/ci.yml/badge.svg)](https://github.com/francoparodi/footballscore_pi/actions/workflows/ci.yml)
[![Python](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue)](pyproject.toml)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

A live scoreboard for table football, running on a
[Raspberry Pi](https://www.raspberrypi.com/). An infrared sensor (TCRT5000)
inside each goal detects the ball and the score is pushed in real time, over
Socket.IO, to every browser showing the page. Goals can also be added, removed
or reset from the page.

![Scoreboard](docs/index.png)

## How it works

```
 ball ──► TCRT5000 ──► RPi.GPIO edge callback ──► Scoreboard ──► Socket.IO broadcast ──► browsers
                                                     ▲
 browser (POST /teams/<team>/goal | undo | /reset) ──┘
```

- **`footballscore_pi/sensors.py`** – `GoalSensorMonitor` configures one input
  per goal and maps a rising edge to a goal for that team. A 2-second bounce
  time keeps a slow ball from being counted twice.
- **`footballscore_pi/scoreboard.py`** – `Scoreboard` holds the score behind a
  lock, since sensor callbacks and HTTP requests run on different threads.
- **`footballscore_pi/events.py`** – sends the score on connect and broadcasts
  it after every change.
- **`footballscore_pi/views.py`** – the scoreboard page and the `POST`
  endpoints for manual corrections.
- **`footballscore_pi/hardware.py`** – imports `RPi.GPIO` when available and
  falls back to an in-memory stub (`gpio_stub.py`) otherwise.

## Hardware

| TCRT5000 module | Raspberry Pi                         |
| --------------- | ------------------------------------ |
| VCC             | 3V3                                  |
| GND             | GND                                  |
| D0 (red goal)   | Physical pin 8                       |
| D0 (blue goal)  | Physical pin 12                      |

![Connection schema](docs/connection_schema.png)

![TCRT5000 IR sensor](docs/TCRT5000_IR_Sensor.png)

The Fritzing source is in [`docs/FootballScore_pi.fzz`](docs/FootballScore_pi.fzz).

## Getting started

Requires Python 3.10 or later.

```sh
git clone https://github.com/francoparodi/footballscore_pi.git
cd footballscore_pi
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[pi]"      # on the Raspberry Pi
# pip install -e ".[dev]"   # on a development machine (no GPIO needed)
python wsgi.py              # http://raspberrypi.local:5000
```

### Production

Flask-SocketIO needs a single worker; the threaded worker handles WebSocket
connections through `simple-websocket`:

```sh
SECRET_KEY=change-me gunicorn -k gthread --threads 50 -w 1 -b 0.0.0.0:8080 wsgi:app
```

### Configuration

| Variable         | Default | Description                                     |
| ---------------- | ------- | ----------------------------------------------- |
| `SECRET_KEY`     | random  | Flask secret key.                               |
| `GOAL_BOUNCE_MS` | `2000`  | Minimum time between two goals on one sensor.   |
| `GPIO_ENABLED`   | `1`     | Set to `0` to run the web UI without GPIO.      |

Sensor pins are defined in `SENSOR_PINS` in
[`footballscore_pi/config.py`](footballscore_pi/config.py).

## Development

```sh
pip install -e ".[dev]"
pre-commit install
pytest --cov
```

Tests use `gpio_stub.simulate_edge(pin)` to emulate the ball crossing a sensor.

## License

Released under the [MIT License](LICENSE).
