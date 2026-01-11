import os

from sqlmodel import Session, select

from app.core import security
from app.database import engine, init_db
from app.models import User


def seed_user():
    # Ensure data directory exists for local sqlite
    if not os.path.exists("data"):
        os.makedirs("data")
    
    init_db()
    with Session(engine) as session:
        # Check if admin already exists
        statement = select(User).where(User.username == "admin")
        existing_user = session.exec(statement).first()
        if existing_user:
            print("Admin user already exists.")
            return

        admin_user = User(
            username="admin",
            email="admin@example.com",
            hashed_password=security.get_password_hash("password123"),
            is_superuser=True,
        )
        session.add(admin_user)
        session.commit()
        print("Admin user created successfully!")
        print("Username: admin")
        print("Password: password123")


if __name__ == "__main__":
    seed_user()
