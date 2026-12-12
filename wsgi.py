"""WSGI entry point, e.g. ``gunicorn -k gthread --threads 50 -w 1 wsgi:app``."""

from footballscore_pi import create_app
from footballscore_pi.extensions import socketio

app = create_app()

if __name__ == "__main__":
    # Development server only; listens on all interfaces so the page is reachable
    # from other devices on the LAN. Use gunicorn in production (see README).
    socketio.run(app, host="0.0.0.0", port=5000, allow_unsafe_werkzeug=True)
