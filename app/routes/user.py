from flask import Blueprint, render_template, session
from app.models.user import User
from app.utils.auth import login_required, role_required

user_bp = Blueprint("user", __name__)


@user_bp.route("/user/dashboard")
@login_required
@role_required(User.ROLE_TREKKER)
def user_dashboard():
    return render_template("user/dashboard.html")

@user_bp.route("/profile")
@login_required
@role_required(User.ROLE_TREKKER)
def profile():
    user = User.query.get(session["user_id"])

    return render_template(
        "user/profile.html",
        user=user,
        User=User
    )