from flask import Blueprint, render_template
from app.models.user import User
from app.utils.auth import login_required, role_required

staff_bp = Blueprint("staff", __name__)


@staff_bp.route("/staff/dashboard")
@login_required
@role_required(User.ROLE_STAFF)
def staff_dashboard():
    return render_template("staff/dashboard.html")