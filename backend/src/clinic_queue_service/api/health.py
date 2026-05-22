from fastapi import APIRouter

from clinic_queue_service.schemas.health import HealthResponse

router = APIRouter(prefix="/health", tags=["health"])


@router.get("", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Basic liveness endpoint for load balancers and smoke tests."""
    return HealthResponse(status="ok", service="clinic-queue-service")

