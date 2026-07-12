from flask import Blueprint, render_template, request, session

from app.models import trek
from app.models.trek import Trek
from app.models.user import User
from app.models.booking import Booking
from app.utils.auth import login_required, role_required

user_treks_bp = Blueprint(
    "user_treks",
    __name__
)


@user_treks_bp.route("/user/treks")
@login_required
@role_required(User.ROLE_TREKKER)
def browse_treks():

    search = request.args.get("search", "").strip()

    query = Trek.query.filter(
        Trek.status == Trek.STATUS_OPEN,
        Trek.available_slots > 0
    )

    if search:

        query = query.filter(
            (Trek.trek_name.ilike(f"%{search}%")) |
            (Trek.location.ilike(f"%{search}%"))
        )

    treks = query.order_by(Trek.start_date).all()

    booked_treks = {
        booking.trek_id
        for booking in Booking.query.filter_by(
            user_id=session["user_id"]
        ).all()
    }


    return render_template(
        "user/trek_list.html",
        treks=treks,
        search=search,
        booked_treks=booked_treks,
        Trek=Trek,
    )


@user_treks_bp.route("/user/treks/<int:trek_id>")
@login_required
@role_required(User.ROLE_TREKKER)
def trek_details(trek_id):

    trek = Trek.query.get_or_404(trek_id)
    
    already_booked = Booking.query.filter_by(
        user_id=session["user_id"],
        trek_id=trek.trek_id
    ).first() is not None

    return render_template(
        "user/trek_details.html",
        trek=trek,
        Trek=Trek,
        already_booked=already_booked
    )