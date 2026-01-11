import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from sqlmodel import Session, select

from .api import auth, comments, posts
from .api import settings as api_settings
from .api import uploads, users
from .core import security
from .core.config import settings
from .database import engine, init_db
from .models import User


def seed_user():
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


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Ensure uploads and data directories exist
    for directory in ["uploads", "data"]:
        if not os.path.exists(directory):
            os.makedirs(directory)
    # Startup logic
    init_db()
    seed_user()
    yield
    # Shutdown logic (if any)


app = FastAPI(title=settings.PROJECT_NAME, lifespan=lifespan)


# Mount static files for uploads
app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

# Set up CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["Content-Disposition"],
)


app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(posts.router, prefix="/posts", tags=["posts"])
app.include_router(comments.router, prefix="/comments", tags=["comments"])
app.include_router(users.router, prefix="/users", tags=["users"])
app.include_router(api_settings.router, prefix="/settings", tags=["settings"])
app.include_router(uploads.router, prefix="/uploads", tags=["uploads"])


@app.get("/")
def root():
    return {"message": "Welcome to MyBlog API"}
