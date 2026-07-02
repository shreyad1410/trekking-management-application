from datetime import datetime
from . import db


class Booking(db.Model):
    __tablename__ = "bookings"

    # Status Constants
    STATUS_BOOKED = "booked"
    STATUS_CANCELLED = "cancelled"
    STATUS_COMPLETED = "completed"

    # Columns
    booking_id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False
    )

    trek_id = db.Column(
        db.Integer,
        db.ForeignKey("treks.trek_id"),
        nullable=False
    )

    booking_date = db.Column(
        db.DateTime,
        default=datetime.utcnow
    )

    status = db.Column(
        db.String(20),
        nullable=False,
        default=STATUS_BOOKED
    )

    user = db.relationship(
        "User",
        back_populates="bookings"
    )

    trek = db.relationship(
        "Trek",
        back_populates="bookings"
    )

    def __repr__(self):
        return f"<Booking {self.booking_id}>"