from flask import Blueprint, render_template, redirect, url_for, flash

from app.models import db
from app.models.booking import Booking
from app.models.user import User
from app.models.trek import Trek
from app.utils.auth import login_required, role_required

admin_dashboard_bp = Blueprint(
    "admin_dashboard",
    __name__
)

@admin_dashboard_bp.route("/admin/dashboard")
@login_required
@role_required(User.ROLE_ADMIN)
def admin_dashboard():

    total_trekkers = User.query.filter_by(
        role=User.ROLE_TREKKER
    ).count()

    total_staff = User.query.filter_by(
        role=User.ROLE_STAFF
    ).count()

    pending_staff = User.query.filter_by(
        role=User.ROLE_STAFF,
        status=User.STATUS_PENDING
    ).count()

    total_treks = Trek.query.count()

    total_bookings = Booking.query.count()

    recent_treks = Trek.query.order_by(
        Trek.created_at.desc()
    ).limit(5).all()

    return render_template(
        "admin/dashboard.html",
        total_trekkers=total_trekkers,
        total_staff=total_staff,
        pending_staff=pending_staff,
        total_treks=total_treks,
        total_bookings=total_bookings,
        recent_treks=recent_treks,
        Trek=Trek
    )
