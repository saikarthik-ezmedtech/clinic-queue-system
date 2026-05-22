from sqlalchemy import select
from sqlalchemy.orm import Session

from clinic_queue_service.models.user_model import User


def get_user_by_email(db: Session, email: str) -> User | None:
    """Fetch one user by email.

    Repositories own database queries, keeping SQLAlchemy details out of the
    service and API layers.
    """
    statement = select(User).where(User.email == email)
    return db.scalars(statement).first()


def get_user_by_id(db: Session, user_id: int) -> User | None:
    """Fetch one user by primary key."""
    statement = select(User).where(User.id == user_id)
    return db.scalars(statement).first()


def create_user(db: Session, *, email: str, hashed_password: str, role: str) -> User:
    """Persist a new user and return the refreshed ORM object."""
    user = User(email=email, hashed_password=hashed_password, role=role)

    db.add(user)
    db.commit()
    db.refresh(user)

    return user
