from fastapi import APIRouter, BackgroundTasks, Depends
from sqlalchemy.orm import Session

from clinic_queue_service.core.dependencies import get_current_user
from clinic_queue_service.db.session import get_db_session
from clinic_queue_service.models.appointment_model import Appointment
from clinic_queue_service.models.user_model import User
from clinic_queue_service.schemas.appointment_schema import (
    AppointmentResponseSchema,
    CreateAppointmentSchema,
    UpdateAppointmentStatusSchema,
)
from clinic_queue_service.services import appointment_service

router = APIRouter(prefix="/appointments", tags=["appointments"])


@router.post("", response_model=AppointmentResponseSchema, status_code=201)
def create_appointment(
    payload: CreateAppointmentSchema,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> Appointment:
    """Create a WAITING appointment for a patient and doctor."""
    return appointment_service.create_appointment(db, payload, current_user, background_tasks)


@router.get("", response_model=list[AppointmentResponseSchema])
def get_appointments(
    db: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> list[Appointment]:
    """List appointments for the authenticated clinic user."""
    _ = current_user
    return appointment_service.get_appointments(db)


@router.patch("/{appointment_id}/status", response_model=AppointmentResponseSchema)
def update_appointment_status(
    appointment_id: int,
    payload: UpdateAppointmentStatusSchema,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> Appointment:
    """Update an appointment lifecycle status."""
    _ = current_user
    return appointment_service.update_appointment_status(
        db,
        appointment_id,
        payload.status,
        background_tasks,
    )
