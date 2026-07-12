from flask import Flask
from config import Config
from app.models import db

from app.routes.auth import auth_bp
from app.routes.admin_dashboard import admin_dashboard_bp
from app.routes.admin_staff import admin_staff_bp 
from app.routes.admin_treks import admin_treks_bp 
from app.routes.admin_users import admin_users_bp
from app.routes.user import user_bp
from app.routes.user_treks import user_treks_bp
from app.routes.user_booking import user_booking_bp
from app.routes.staff_dashboard import staff_dashboard_bp
from app.routes.staff_treks import staff_treks_bp
from app.routes.staff import staff_bp


def create_app():
    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    # Register Blueprints
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_dashboard_bp)
    app.register_blueprint(admin_staff_bp)
    app.register_blueprint(admin_treks_bp)
    app.register_blueprint(admin_users_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(user_treks_bp)
    app.register_blueprint(user_booking_bp)
    app.register_blueprint(staff_dashboard_bp)
    app.register_blueprint(staff_treks_bp)
    app.register_blueprint(staff_bp)

    return app