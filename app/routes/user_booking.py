from flask import Blueprint, abort, redirect, render_template, url_for, flash, session

from app.models import db
from app.models.user import User
from app.models.trek import Trek
from app.models.booking import Booking
from app.utils.auth import login_required, role_required

user_booking_bp = Blueprint(
    "user_booking",
    __name__
)


@user_booking_bp.route("/book/<int:trek_id>")
@login_required
@role_required(User.ROLE_TREKKER)
def book_trek(trek_id):

    trek = Trek.query.get_or_404(trek_id)

    user = User.query.get(session["user_id"])

    # Trek must be open
    if trek.status != Trek.STATUS_OPEN:

        flash("This trek is not open for booking.", "error")

        return redirect(url_for("user_treks.browse_treks"))

    # Slots available
    if trek.available_slots <= 0:

        flash("No slots available.", "error")

        return redirect(url_for("user_treks.browse_treks"))

    # Duplicate booking
    existing = Booking.query.filter_by(
        user_id=user.user_id,
        trek_id=trek.trek_id
    ).first()

    if existing:
        flash("You have already booked this trek.", "warning")
        return redirect(
            url_for("user_treks.trek_details", trek_id=trek_id)
        )

    booking = Booking(
        user_id=user.user_id,
        trek_id=trek.trek_id,
        status=Booking.STATUS_BOOKED
    )

    db.session.add(booking)

    trek.available_slots -= 1

    db.session.commit()

    flash("Trek booked successfully!", "success")

    return redirect(url_for("user_treks.browse_treks"))

@user_booking_bp.route("/user/bookings")
@login_required
@role_required(User.ROLE_TREKKER)
def my_bookings():

    bookings = Booking.query.filter_by(
        user_id=session["user_id"]
    ).order_by(
        Booking.booking_date.desc()
    ).all()

    return render_template(
        "user/my_bookings.html",
        bookings=bookings,
        Booking=Booking,
        Trek=Trek
    )


@user_booking_bp.route("/user/bookings/<int:booking_id>")
@login_required
@role_required(User.ROLE_TREKKER)
def booking_details(booking_id):

    booking = Booking.query.get_or_404(booking_id)

    if booking.user_id != session["user_id"]:
        abort(403)

    return render_template(
        "user/booking_details.html",
        booking=booking,
        Booking=Booking,
        Trek=Trek
    )

@user_booking_bp.route("/history")
@login_required
@role_required(User.ROLE_TREKKER)
def history():

    bookings = Booking.query\
        .join(Trek)\
        .filter(
            Booking.user_id == session["user_id"],
            Trek.status == Trek.STATUS_COMPLETED
        )\
        .all()

    return render_template(
        "user/history.html",
        bookings=bookings
    )