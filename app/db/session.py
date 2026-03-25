from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session, sessionmaker

from app.core.config import settings

connect_args: dict[str, object] = {}
if settings.DATABASE_URL.startswith("sqlite"):
    # SQLite needs this for cross-thread usage in FastAPI/test environments.
    connect_args = {"check_same_thread": False}

engine = create_engine(settings.DATABASE_URL, pool_pre_ping=True, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


# Import models so Base.metadata contains table definitions.
# Without this, Base.metadata.create_all() may create zero tables.
from app.models.contact import ContactMessage  # noqa: E402,F401
from app.models.user import User  # noqa: E402,F401


def get_db() -> Generator[Session, None, None]:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
