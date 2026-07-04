from flask import Blueprint
from app.models.user import User
from app.utils.auth import login_required, role_required

staff_bp = Blueprint("staff", __name__)


@staff_bp.route("/staff/dashboard")
@login_required
@role_required(User.ROLE_STAFF)
def staff_dashboard():
    return "<h2>Staff Dashboard</h2>"