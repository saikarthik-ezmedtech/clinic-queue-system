from collections.abc import Generator

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker

from clinic_queue_service.core.config import get_settings

settings = get_settings()

# The engine manages the PostgreSQL connection pool for the application.
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,
)

# SessionLocal creates short-lived units of work for API requests.
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
)


def get_db_session() -> Generator[Session, None, None]:
    """FastAPI dependency that provides one database session per request."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

