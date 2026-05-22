from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from sqlalchemy.orm import Session

from clinic_queue_service.core.config import get_settings
from clinic_queue_service.core.jwt import verify_access_token
from clinic_queue_service.db.session import get_db_session
from clinic_queue_service.models.user_model import User
from clinic_queue_service.repositories.user_repository import get_user_by_email

settings = get_settings()

# Registers Bearer token authentication in OpenAPI/Swagger.
# Swagger UI uses tokenUrl to display the Authorize flow metadata.
oauth2_scheme = OAuth2PasswordBearer(tokenUrl=f"{settings.api_v1_prefix}/auth/login")


def authentication_error(detail: str = "Not authenticated") -> HTTPException:
    """Return a standard 401 error for protected routes."""
    return HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail=detail,
        headers={"WWW-Authenticate": "Bearer"},
    )


def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: Session = Depends(get_db_session),
) -> User:
    """Authenticate the request and return the current database user.

    Flow:
    1. OAuth2PasswordBearer extracts the Bearer token from Authorization.
    2. Verify and decode the JWT.
    3. Load the user from PostgreSQL.
    4. Return the authenticated User object to the route.
    """
    payload = verify_access_token(token)
    email = payload.get("sub")
    if not isinstance(email, str) or not email:
        raise authentication_error("Invalid token payload")

    user = get_user_by_email(db, email)
    if not user:
        raise authentication_error("User no longer exists")

    return user
