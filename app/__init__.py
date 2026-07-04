from flask import Flask
from config import Config
from app.models import db

from app.routes.auth import auth_bp
from app.routes.admin import admin_bp
from app.routes.staff import staff_bp
from app.routes.user import user_bp


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.register_blueprint(staff_bp)
    app.register_blueprint(user_bp)

    return app