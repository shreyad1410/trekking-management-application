from . import db


class StaffProfile(db.Model):
    __tablename__ = "staff_profiles"

    staff_profile_id = db.Column(db.Integer, primary_key=True)

    user_id = db.Column(
        db.Integer,
        db.ForeignKey("users.user_id"),
        nullable=False,
        unique=True
    )

    experience_years = db.Column(db.Integer, default=0)

    emergency_contact = db.Column(db.String(15))

    bio = db.Column(db.Text)

    user = db.relationship(
        "User",
        back_populates="staff_profile"
    )

    def __repr__(self):
        return f"<StaffProfile User ID: {self.user_id}>"