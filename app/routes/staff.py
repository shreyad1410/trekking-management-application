from flask import Blueprint, redirect, render_template, url_for, flash, session, request

from app.models import db
from app.models.user import User
from app.utils.auth import login_required, role_required

staff_bp = Blueprint("staff", __name__)

@staff_bp.route("/staff/profile", methods=["GET", "POST"])
@login_required
@role_required(User.ROLE_STAFF)
def profile():

    staff = User.query.get_or_404(session["user_id"])

    if request.method == "POST":

        staff.full_name = request.form["full_name"]
        staff.phone = request.form["phone"]

        db.session.commit()

        flash("Profile updated successfully.", "success")

        return redirect(url_for("staff.profile"))

    return render_template(
        "staff/profile.html",
        staff=staff
    )