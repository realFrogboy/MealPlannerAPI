"""Database engine, base model class, and session dependency."""

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

from app.core.config import settings

engine = create_engine(
    settings.database_url,
    connect_args={"check_same_thread": False},  # SQLite only
)


class Base(DeclarativeBase):  # pylint: disable=too-few-public-methods
    """Base class for all SQLAlchemy models."""


def get_db():
    """Yield a database session and close it after the request."""
    with Session(engine) as session:
        yield session
