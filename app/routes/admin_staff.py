from flask import Blueprint, render_template, redirect, request, url_for, flash

from app.models import db
from app.models.user import User
from app.utils.auth import login_required, role_required

admin_staff_bp = Blueprint(
    "admin_staff",
    __name__
)

@admin_staff_bp.route("/staff")
@login_required
@role_required(User.ROLE_ADMIN)
def manage_staff():

    search = request.args.get("search", "").strip()

    query = User.query.filter(
        User.role == User.ROLE_STAFF
    )

    if search:

        query = query.filter(
            (User.full_name.ilike(f"%{search}%")) |
            (User.email.ilike(f"%{search}%"))
        )

    staff_members = query.order_by(User.full_name).all()

    return render_template(
        "admin/manage_staff.html",
        staff_members=staff_members,
        User=User,
        search=search
    )

@admin_staff_bp.route("/admin/staff/approve/<int:user_id>")
@login_required
@role_required(User.ROLE_ADMIN)
def approve_staff(user_id):

    staff = User.query.get_or_404(user_id)

    staff.status = User.STATUS_ACTIVE

    db.session.commit()

    flash("Staff approved successfully!", "success")

    return redirect(url_for("admin_staff.manage_staff"))
