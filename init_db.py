from app import create_app
from app.models import db
from app.models.user import User
from werkzeug.security import generate_password_hash

app = create_app()

with app.app_context():

    db.create_all()

    admin = User.query.filter_by(role=User.ROLE_ADMIN).first()

    if not admin:

        admin = User(
            full_name="Administrator",
            email="admin@trek.com",
            password_hash=generate_password_hash("admin123"),
            phone="9999999999",
            role=User.ROLE_ADMIN,
            status=User.STATUS_ACTIVE
        )

        db.session.add(admin)
        db.session.commit()

        print("Default Admin Created!")

    else:
        print("Admin already exists!")

    print("Database initialized successfully!")