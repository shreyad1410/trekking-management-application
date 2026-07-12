from datetime import datetime

from flask import Blueprint, render_template, redirect, request, url_for, flash

from app.models import db
from app.models.user import User
from app.models.trek import Trek

from app.utils.auth import login_required, role_required

admin_treks_bp = Blueprint(
    "admin_treks",
    __name__
)

@admin_treks_bp.route("/treks")
@login_required
@role_required(User.ROLE_ADMIN)
def manage_treks():

    search = request.args.get("search", "").strip()

    status = request.args.get("status", "")

    difficulty = request.args.get("difficulty", "")


    query = Trek.query

    if search:

        query = query.filter(
            (Trek.trek_name.ilike(f"%{search}%")) |
            (Trek.location.ilike(f"%{search}%")) |
            (Trek.difficulty.ilike(f"%{search}%"))
        )

    treks = query.order_by(Trek.start_date).all()

    return render_template(
        "admin/trek_list.html",
        treks=treks,
        search=search,
        Trek=Trek
    )

@admin_treks_bp.route("/treks/create", methods=["GET", "POST"])
@login_required
@role_required(User.ROLE_ADMIN)
def create_trek():

    staff_members = User.query.filter(
        User.role == User.ROLE_STAFF,
        User.status == User.STATUS_ACTIVE
    ).all()

    difficulties = [
        Trek.DIFFICULTY_EASY,
        Trek.DIFFICULTY_MODERATE,
        Trek.DIFFICULTY_HARD
    ]

    if request.method == "POST":

        trek_name = request.form["trek_name"].strip()
        location = request.form["location"].strip()
        difficulty = request.form["difficulty"]

        duration = int(request.form["duration"])
        total_slots = int(request.form["total_slots"])

        assigned_staff_id = request.form.get("assigned_staff_id")

        start_date = datetime.strptime(
            request.form["start_date"],
            "%Y-%m-%d"
        ).date()

        end_date = datetime.strptime(
            request.form["end_date"],
            "%Y-%m-%d"
        ).date()

        description = request.form["description"]

        # -----------------------
        # Validation
        # -----------------------

        existing = Trek.query.filter_by(
            trek_name=trek_name
        ).first()

        if existing:

            flash("Trek name already exists.", "error")

            return redirect(url_for("admin_treks.create_trek"))

        if end_date <= start_date:

            flash("End date must be after start date.", "error")

            return redirect(url_for("admin_treks.create_trek"))

        if total_slots <= 0:

            flash("Total slots must be greater than zero.", "error")

            return redirect(url_for("admin_treks.create_trek"))

        new_trek = Trek(

            trek_name=trek_name,

            location=location,

            difficulty=difficulty,

            duration=duration,

            total_slots=total_slots,

            available_slots=total_slots,

            assigned_staff_id=assigned_staff_id if assigned_staff_id else None,

            start_date=start_date,

            end_date=end_date,

            description=description,

            status=Trek.STATUS_OPEN

        )

        db.session.add(new_trek)

        db.session.commit()

        flash(
            "Trek created successfully.",
            "success"
        )

        return redirect(url_for("admin_treks.manage_treks"))

    return render_template(
        "admin/trek_form.html",
        staff_members=staff_members,
        difficulties=difficulties,
        trek=None,
        page_title="Add New Trek"
    )


@admin_treks_bp.route("/treks/<int:trek_id>/edit", methods=["GET", "POST"])
@login_required
@role_required(User.ROLE_ADMIN)
def edit_trek(trek_id):

    trek = Trek.query.get_or_404(trek_id)

    staff_members = User.query.filter(
        User.role == User.ROLE_STAFF,
        User.status == User.STATUS_ACTIVE
    ).all()

    difficulties = [
        Trek.DIFFICULTY_EASY,
        Trek.DIFFICULTY_MODERATE,
        Trek.DIFFICULTY_HARD
    ]

    if request.method == "POST":

        trek_name = request.form["trek_name"].strip()
        location = request.form["location"].strip()
        difficulty = request.form["difficulty"]

        duration = int(request.form["duration"])
        total_slots = int(request.form["total_slots"])

        assigned_staff_id = request.form.get("assigned_staff_id")

        start_date = datetime.strptime(
            request.form["start_date"],
            "%Y-%m-%d"
        ).date()

        end_date = datetime.strptime(
            request.form["end_date"],
            "%Y-%m-%d"
        ).date()

        description = request.form["description"]

        existing = Trek.query.filter(
            Trek.trek_name == trek_name,
            Trek.trek_id != trek_id
        ).first()

        if existing:

            flash("Trek name already exists.", "error")

            return redirect(
                url_for("admin_treks.edit_trek", trek_id=trek_id)
            )

        if end_date <= start_date:

            flash(
                "End date must be after start date.",
                "error"
            )

            return redirect(
                url_for("admin_treks.edit_trek", trek_id=trek_id)
            )

        if total_slots <= 0:

            flash(
                "Total slots must be greater than zero.",
                "error"
            )

            return redirect(
                url_for("admin_treks.edit_trek", trek_id=trek_id)
            )
        
        booked_slots = trek.total_slots - trek.available_slots

        if total_slots < booked_slots:

            flash(
                "Total slots cannot be less than booked slots.",
                "error"
            )

            return redirect(
                url_for("admin_treks.edit_trek", trek_id=trek_id)
            )

        trek.trek_name = trek_name
        trek.location = location
        trek.difficulty = difficulty
        trek.duration = duration

        trek.available_slots += (
            total_slots - trek.total_slots
        )

        trek.total_slots = total_slots

        trek.assigned_staff_id = (
            int(assigned_staff_id)
            if assigned_staff_id
            else None
        )

        trek.start_date = start_date
        trek.end_date = end_date
        trek.description = description

        db.session.commit()

        flash(
            "Trek updated successfully.",
            "success"
        )

        return redirect(
            url_for("admin_treks.manage_treks")
        )
    
    return render_template(
        "admin/trek_form.html",
        trek=trek,
        staff_members=staff_members,
        difficulties=difficulties,
        page_title="Edit Trek"
    )

@admin_treks_bp.route("/treks/<int:trek_id>/delete", methods=["POST"])
@login_required
@role_required(User.ROLE_ADMIN)
def delete_trek(trek_id):

    trek = Trek.query.get_or_404(trek_id)

    # Don't delete if bookings exist
    if trek.bookings:

        flash(
            "Cannot delete a trek that has bookings.",
            "error"
        )

        return redirect(url_for("admin_treks.manage_treks"))

    db.session.delete(trek)
    db.session.commit()

    flash(
        "Trek deleted successfully.",
        "success"
    )

    return redirect(url_for("admin_treks.manage_treks"))
