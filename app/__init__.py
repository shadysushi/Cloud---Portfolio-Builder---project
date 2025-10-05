import os
from pathlib import Path
from typing import Any

from flask import Flask, render_template
from dotenv import load_dotenv

from .config import get_config
from .extensions import db, login_manager, csrf


def create_app(test_config: dict[str, Any] | None = None) -> Flask:
    load_dotenv(override=False)

    app = Flask(__name__, instance_relative_config=True, static_folder="static", template_folder="templates")

    # Ensure instance folder exists (used for sqlite db by default)
    try:
        Path(app.instance_path).mkdir(parents=True, exist_ok=True)
    except OSError:
        pass

    # Configure app
    app.config.from_object(get_config())
    if test_config:
        app.config.update(test_config)

    # Init extensions
    db.init_app(app)
    login_manager.init_app(app)
    csrf.init_app(app)

    login_manager.login_view = "auth.login"

    # Import models so that SQLAlchemy knows about them
    from . import models  # noqa: F401

    # Register blueprints
    from .auth.routes import bp as auth_bp
    from .dashboard.routes import bp as dashboard_bp
    from .public.routes import bp as public_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(dashboard_bp)
    app.register_blueprint(public_bp)

    # Error handlers
    @app.errorhandler(404)
    def not_found(_):
        return render_template("404.html"), 404

    @app.errorhandler(500)
    def server_error(_):
        return render_template("500.html"), 500

    return app
