from flask import (
    Blueprint,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session
)
from werkzeug.security import generate_password_hash,check_password_hash

from app.models import db
from app.models.user import User
from app.models.staff_profile import StaffProfile

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/")
def home():
    return render_template("home.html")


@auth_bp.route("/register")
def register():
    return render_template("auth/register.html")

@auth_bp.route("/register/user", methods=["GET", "POST"])
def register_user():

    if request.method == "POST":

        full_name = request.form["full_name"]
        email = request.form["email"]
        phone = request.form["phone"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # Password match check
        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect(url_for("auth.register_user"))

        # Duplicate email check
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered.", "error")
            return redirect(url_for("auth.register_user"))

        # Create new trekker
        new_user = User(
            full_name=full_name,
            email=email,
            phone=phone,
            password_hash=generate_password_hash(password),
            role=User.ROLE_TREKKER,
            status=User.STATUS_ACTIVE
        )

        db.session.add(new_user)
        db.session.commit()

        flash("Registration successful! Please login.", "success")

        return redirect(url_for("auth.home"))

    return render_template("auth/register_user.html")


@auth_bp.route("/register/staff", methods=["GET", "POST"])
def register_staff():

    if request.method == "POST":

        full_name = request.form["full_name"]
        email = request.form["email"]
        phone = request.form["phone"]
        experience_years = request.form["experience_years"]
        emergency_contact = request.form["emergency_contact"]
        bio = request.form["bio"]
        password = request.form["password"]
        confirm_password = request.form["confirm_password"]

        # Password validation
        if password != confirm_password:
            flash("Passwords do not match.", "error")
            return redirect(url_for("auth.register_staff"))

        # Email validation
        existing_user = User.query.filter_by(email=email).first()

        if existing_user:
            flash("Email already registered.", "error")
            return redirect(url_for("auth.register_staff"))

        # Create staff user
        new_staff = User(
            full_name=full_name,
            email=email,
            phone=phone,
            password_hash=generate_password_hash(password),
            role=User.ROLE_STAFF,
            status=User.STATUS_PENDING
        )

        db.session.add(new_staff)
        db.session.flush()   
        

        profile = StaffProfile(
            user_id=new_staff.user_id,
            experience_years=int(experience_years),
            emergency_contact=emergency_contact,
            bio=bio
        )

        db.session.add(profile)
        db.session.commit()

        flash("Registration successful! Wait for Admin approval before logging in.", "success")

        return redirect(url_for("auth.home"))

    return render_template("auth/register_staff.html")


@auth_bp.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        user = User.query.filter_by(email=email).first()

        # Email not found
        if not user:
            flash("Invalid email or password.", "error")
            return redirect(url_for("auth.login"))

        # Wrong password
        if not check_password_hash(user.password_hash, password):
            flash("Invalid email or password.", "error")
            return redirect(url_for("auth.login"))

        if user.status == User.STATUS_PENDING:
            flash("Your account is waiting for Admin approval.", "error")
            return redirect(url_for("auth.login"))

        if user.status == User.STATUS_INACTIVE:
            flash("Your account has been deactivated.", "error")
            return redirect(url_for("auth.login"))

        # Create Session
        session["user_id"] = user.user_id      
        session["role"] = user.role
        session["name"] = user.full_name

        # Redirect by role

        if user.role == User.ROLE_ADMIN:
            return redirect(url_for("admin_dashboard.admin_dashboard"))

        elif user.role == User.ROLE_STAFF:
            return redirect(url_for("admin_staff.admin_staff_dashboard"))

        else:
            return redirect(url_for("user.user_dashboard"))

    return render_template("auth/login.html")


@auth_bp.route("/logout")
def logout():

    session.clear()

    flash("You have been logged out successfully.", "success")

    return redirect(url_for("auth.home"))