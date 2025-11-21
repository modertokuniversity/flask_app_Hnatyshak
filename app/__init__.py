from flask import Flask

app = Flask(__name__)

# секретний ключ для сесій, CSRF і flash
app.config["SECRET_KEY"] = "change_me_to_random_string"

from app import views
from app.users import users_bp
from app.products import products_bp

app.register_blueprint(users_bp)
app.register_blueprint(products_bp)
