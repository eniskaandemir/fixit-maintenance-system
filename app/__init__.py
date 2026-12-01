import os
import secrets
from pathlib import Path

from flask import Flask

from . import auth, db, request_views


def create_app(test_config=None):
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("FIXIT_SECRET_KEY") or secrets.token_hex(32),
        DATABASE=os.path.join(app.instance_path, "fixit.sqlite3"),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
    )
    if test_config is not None:
        app.config.update(test_config)

    Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    db.init_app(app)
    app.register_blueprint(auth.bp)
    app.register_blueprint(request_views.bp)

    @app.get("/")
    def home():
        return {
            "name": "FixIt",
            "description": "Apartment Maintenance Request System",
            "status": "running",
        }, 200

    @app.get("/health")
    def health():
        return {"status": "ok"}, 200

    return app
