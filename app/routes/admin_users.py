from flask import Blueprint, redirect, render_template, request, url_for, flash

from app.models import db
from app.models.user import User
from app.utils.auth import login_required, role_required


admin_users_bp = Blueprint(
    "admin_users",
    __name__
)

@admin_users_bp.route("/users")
@login_required
@role_required(User.ROLE_ADMIN)
def manage_users():

    search = request.args.get("search", "").strip()

    users = User.query.filter(
        User.role == User.ROLE_TREKKER
    )

    if search:
        users = users.filter(
            (User.full_name.ilike(f"%{search}%")) |
            (User.email.ilike(f"%{search}%"))
        )

    users = users.order_by(User.full_name).all()

    return render_template(
        "admin/manage_users.html",
        users=users,
        User=User,
        search=search
    )

@admin_users_bp.route("/users/<int:user_id>/deactivate")
@login_required
@role_required(User.ROLE_ADMIN)
def deactivate_user(user_id):

    user = User.query.get_or_404(user_id)

    user.status = User.STATUS_INACTIVE

    db.session.commit()

    flash("User deactivated successfully.", "success")

    return redirect(url_for("admin_users.manage_users"))

@admin_users_bp.route("/users/<int:user_id>/activate")
@login_required
@role_required(User.ROLE_ADMIN)
def activate_user(user_id):

    user = User.query.get_or_404(user_id)

    user.status = User.STATUS_ACTIVE

    db.session.commit()

    flash("User activated successfully.", "success")

    return redirect(url_for("admin_users.manage_users"))