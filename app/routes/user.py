from flask import Blueprint
from app.models.user import User
from app.utils.auth import login_required, role_required

user_bp = Blueprint("user", __name__)


@user_bp.route("/user/dashboard")
@login_required
@role_required(User.ROLE_TREKKER)
def user_dashboard():
    return "<h2>User Dashboard</h2>"