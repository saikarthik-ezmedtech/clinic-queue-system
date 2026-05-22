from fastapi import APIRouter, Depends

from clinic_queue_service.core.dependencies import get_current_user
from clinic_queue_service.models.user_model import User
from clinic_queue_service.schemas.user_schema import CurrentUserResponseSchema

router = APIRouter(prefix="/users", tags=["users"])


@router.get("/me", response_model=CurrentUserResponseSchema)
def get_me(current_user: User = Depends(get_current_user)) -> User:
    """Return the authenticated user.

    FastAPI runs get_current_user before this route handler. If authentication
    fails, the dependency raises 401 and this function is never called.
    """
    return current_user

