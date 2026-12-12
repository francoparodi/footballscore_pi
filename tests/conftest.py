import pytest

from footballscore_pi import create_app, gpio_stub
from footballscore_pi.config import TestConfig
from footballscore_pi.extensions import socketio


@pytest.fixture
def app():
    gpio_stub.cleanup()
    app = create_app(TestConfig)
    yield app
    app.extensions["goal_sensors"].stop()


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def socket_client(app, client):
    sio = socketio.test_client(app, flask_test_client=client)
    yield sio
    if sio.is_connected():
        sio.disconnect()


@pytest.fixture
def scoreboard(app):
    return app.extensions["scoreboard"]
