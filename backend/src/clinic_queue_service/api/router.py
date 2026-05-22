from fastapi import APIRouter

from clinic_queue_service.api.appointments import router as appointments_router
from clinic_queue_service.api.auth import router as auth_router
from clinic_queue_service.api.health import router as health_router
from clinic_queue_service.api.patients import router as patients_router
from clinic_queue_service.api.users import router as users_router

api_router = APIRouter()
api_router.include_router(appointments_router)
api_router.include_router(auth_router)
api_router.include_router(health_router)
api_router.include_router(patients_router)
api_router.include_router(users_router)
