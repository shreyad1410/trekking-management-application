from datetime import datetime
from . import db


class Trek(db.Model):
    __tablename__ = "treks"

    # Difficulty Constants
    DIFFICULTY_EASY = "easy"
    DIFFICULTY_MODERATE = "moderate"
    DIFFICULTY_HARD = "hard"

    # Status Constants
    STATUS_PENDING = "pending"
    STATUS_OPEN = "open"
    STATUS_CLOSED = "closed"
    STATUS_COMPLETED = "completed"

    # Columns
    trek_id = db.Column(db.Integer, primary_key=True)

    trek_name = db.Column(
        db.String(100),
        unique=True,
        nullable=False
    )

    location = db.Column(db.String(100), nullable=False)

    difficulty = db.Column(db.String(20), nullable=False)

    duration = db.Column(db.Integer, nullable=False)

    total_slots = db.Column(db.Integer, nullable=False)

    available_slots = db.Column(db.Integer, nullable=False)

    assigned_staff_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=True
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default=STATUS_OPEN
    )

    start_date = db.Column(db.Date, nullable=False)

    end_date = db.Column(db.Date, nullable=False)

    description = db.Column(db.Text)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    assigned_staff = db.relationship(
        "User",
        back_populates="assigned_treks"
    )

    bookings = db.relationship(
        "Booking",
        back_populates="trek"
    )

    def __repr__(self):
        return f"<Trek {self.trek_name}>"