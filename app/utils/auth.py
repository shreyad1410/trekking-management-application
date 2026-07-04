from functools import wraps

from flask import session, redirect, url_for, flash

from app.models.user import User


def login_required(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        if "user_id" not in session:
            flash("Please login first.", "error")
            return redirect(url_for("auth.login"))

        return func(*args, **kwargs)

    return wrapper


def role_required(role):

    def decorator(func):

        @wraps(func)
        def wrapper(*args, **kwargs):

            if session.get("role") != role:
                flash("Access denied.", "error")
                return redirect(url_for("auth.home"))

            return func(*args, **kwargs)

        return wrapper

    return decorator