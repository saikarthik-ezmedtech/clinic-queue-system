from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from clinic_queue_service.db.session import get_db_session
from clinic_queue_service.schemas.auth_schema import LoginSchema, SignupSchema, TokenResponseSchema
from clinic_queue_service.services import auth_service

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/signup", response_model=TokenResponseSchema, status_code=201)
def signup(payload: SignupSchema, db: Session = Depends(get_db_session)) -> TokenResponseSchema:
    """Create a user account.

    Request flow: API receives JSON, FastAPI validates it with Pydantic, the
    service applies business rules, and the repository writes to PostgreSQL.
    """
    return auth_service.signup(db, payload)


@router.post("/login", response_model=TokenResponseSchema)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db_session),
) -> TokenResponseSchema:
    """Log in with OAuth2-compatible form data and return a JWT bearer token.

    Swagger's Authorize popup sends username/password as form-data. We map the
    username field to our email-based LoginSchema so service logic stays reused.
    """
    payload = LoginSchema(email=form_data.username, password=form_data.password)
    return auth_service.login(db, payload)
