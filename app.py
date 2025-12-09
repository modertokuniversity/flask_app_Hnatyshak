from flask import Flask, render_template
from config import Config
from extensions import db, migrate, login_manager
from models import User, Category, Recipe
from auth import auth_bp
from recipes import recipes_bp

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)

    app.register_blueprint(auth_bp, url_prefix="/auth")
    app.register_blueprint(recipes_bp)

    @app.route("/")
    def index():
        return render_template("index.html")

    return app

app = create_app()
