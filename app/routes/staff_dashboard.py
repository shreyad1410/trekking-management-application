from flask import Blueprint, render_template, session

from app.models.user import User
from app.models.trek import Trek
from app.models.booking import Booking
from app.utils.auth import login_required, role_required


staff_dashboard_bp = Blueprint(
    "staff_dashboard",
    __name__
)


@staff_dashboard_bp.route("/staff/dashboard")
@login_required
@role_required(User.ROLE_STAFF)
def dashboard():

    staff_id = session["user_id"]

    assigned_treks = Trek.query.filter_by(
        assigned_staff_id=staff_id
    ).all()

    total_treks = len(assigned_treks)

    total_participants = Booking.query.join(Trek).filter(
        Trek.assigned_staff_id == staff_id
    ).count()

    open_treks = Trek.query.filter_by(
    assigned_staff_id=session["user_id"],
    status=Trek.STATUS_OPEN
    ).count()

    return render_template(
        "staff/dashboard.html",
        assigned_treks=assigned_treks,
        total_treks=total_treks,
        total_participants=total_participants,
        open_treks=open_treks,
        Trek=Trek
    )