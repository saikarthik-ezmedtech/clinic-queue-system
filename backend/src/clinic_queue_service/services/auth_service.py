from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from clinic_queue_service.core.jwt import create_access_token
from clinic_queue_service.core.security import hash_password, verify_password
from clinic_queue_service.repositories.user_repository import create_user, get_user_by_email
from clinic_queue_service.schemas.auth_schema import LoginSchema, SignupSchema, TokenResponseSchema


def signup(db: Session, payload: SignupSchema) -> TokenResponseSchema:
    """Register a new user account.

    Flow: validate uniqueness, hash the password, save the user, then issue a
    token so the client can immediately call protected endpoints.
    """
    email = payload.email.strip().lower()

    existing_user = get_user_by_email(db, email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="A user with this email already exists",
        )

    user = create_user(
        db,
        email=email,
        hashed_password=hash_password(payload.password),
        role=payload.role.strip().lower(),
    )
    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id, "role": user.role},
    )

    return TokenResponseSchema(access_token=access_token)


def login(db: Session, payload: LoginSchema) -> TokenResponseSchema:
    """Authenticate an existing user and return a bearer token."""
    email = payload.email.strip().lower()

    user = get_user_by_email(db, email)
    if not user or not verify_password(payload.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )

    access_token = create_access_token(
        data={"sub": user.email, "user_id": user.id, "role": user.role},
    )

    return TokenResponseSchema(access_token=access_token)

