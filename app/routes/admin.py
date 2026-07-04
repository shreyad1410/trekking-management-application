from flask import Blueprint
from app.models.user import User
from app.utils.auth import login_required, role_required

admin_bp = Blueprint("admin", __name__)


@admin_bp.route("/admin/dashboard")
@login_required
@role_required(User.ROLE_ADMIN)
def admin_dashboard():
    return "<h2>Admin Dashboard</h2>"