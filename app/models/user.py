from datetime import datetime
from . import db


class User(db.Model):
    __tablename__ = "users"

    # Role Constants
    ROLE_ADMIN = "admin"
    ROLE_STAFF = "staff"
    ROLE_TREKKER = "trekker"

    # Status Constants
    STATUS_ACTIVE = "active"
    STATUS_PENDING = "pending"
    STATUS_APPROVED = "approved"
    STATUS_BLACKLISTED = "blacklisted"

    # Columns
    user_id = db.Column(db.Integer, primary_key=True)

    full_name = db.Column(db.String(100), nullable=False)

    email = db.Column(db.String(120), unique=True, nullable=False)

    password_hash = db.Column(db.String(255), nullable=False)

    phone = db.Column(db.String(15), nullable=False)

    role = db.Column(
    db.String(20),
    nullable=False,
    default=ROLE_TREKKER
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default=STATUS_ACTIVE
    )

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    staff_profile = db.relationship(
        "StaffProfile",
        back_populates="user",
        uselist=False
    )

    assigned_treks = db.relationship(
        "Trek",
        back_populates="assigned_staff"
    )

    bookings = db.relationship(
        "Booking",
        back_populates="user"
    )

    def __repr__(self):
        return f"<User {self.full_name}>"