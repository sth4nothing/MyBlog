from sqlmodel import Session, SQLModel, create_engine

from .core.config import settings

sqlite_url = f"sqlite:///{settings.DATABASE_PATH}"
engine = create_engine(sqlite_url, connect_args={"check_same_thread": False})


def init_db():
    SQLModel.metadata.create_all(engine)


def get_session():
    with Session(engine) as session:
        yield session
