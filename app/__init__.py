from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

from .config import config

db = SQLAlchemy()


def create_app(config_name: str | None = None):
    """Application factory: створює і налаштовує Flask-застосунок."""
    app = Flask(__name__, instance_relative_config=True)

    if config_name is None:
        from os import getenv
        config_name = getenv("FLASK_CONFIG", "development")

    app_config = config.get(config_name, config["development"])
    app.config.from_object(app_config)

    # ініціалізація розширень
    db.init_app(app)

    # реєстрація блюпринтів
    from app.main.views import main_bp
    from app.users import users_bp
    from app.products import products_bp
    from app.posts import posts_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(users_bp)
    app.register_blueprint(products_bp)
    app.register_blueprint(posts_bp)

    # error handlers
    @app.errorhandler(404)
    def page_not_found(error):  # noqa: ARG001
        return render_template("404.html"), 404

    return app
