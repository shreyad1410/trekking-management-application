from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    abort
)

from app.models import db
from app.models.user import User
from app.models.trek import Trek
from app.models.booking import Booking
from app.utils.auth import login_required, role_required


staff_treks_bp = Blueprint(
    "staff_treks",
    __name__
)


@staff_treks_bp.route("/staff/treks/<int:trek_id>", methods=["GET", "POST"])
@login_required
@role_required(User.ROLE_STAFF)
def manage_trek(trek_id):

    trek = Trek.query.get_or_404(trek_id)

    if trek.assigned_staff_id != session["user_id"]:
        abort(403)

    if request.method == "POST":

        available_slots = int(
            request.form["available_slots"]
        )

        status = request.form["status"]

        if available_slots < 0:

            flash(
                "Available slots cannot be negative.",
                "error"
            )

            return redirect(
                url_for(
                    "staff_treks.manage_trek",
                    trek_id=trek_id
                )
            )

        if available_slots > trek.total_slots:

            flash(
                "Available slots cannot exceed total slots.",
                "error"
            )

            return redirect(
                url_for(
                    "staff_treks.manage_trek",
                    trek_id=trek_id
                )
            )

        trek.available_slots = available_slots
        trek.status = status

        db.session.commit()

        flash(
            "Trek updated successfully.",
            "success"
        )

        return redirect(
            url_for("staff_dashboard.dashboard")
        )

    bookings = Booking.query.filter_by(
        trek_id=trek_id
    ).all()

    return render_template(
        "staff/manage_trek.html",
        trek=trek,
        bookings=bookings,
        Trek=Trek,
        Booking=Booking
    )


@staff_treks_bp.route("/staff/assigned-treks")
@login_required
@role_required(User.ROLE_STAFF)
def assigned_treks():

    treks = Trek.query.filter_by(
        assigned_staff_id=session["user_id"]
    ).all()

    return render_template(
        "staff/assigned_treks.html",
        assigned_treks=treks,
        Trek=Trek
    )