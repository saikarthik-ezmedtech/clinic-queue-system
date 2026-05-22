from fastapi import BackgroundTasks, HTTPException, status
from sqlalchemy.orm import Session

from clinic_queue_service.models.appointment_model import Appointment, AppointmentStatus
from clinic_queue_service.models.user_model import User
from clinic_queue_service.repositories import appointment_repository
from clinic_queue_service.repositories.patient_repository import get_patient_by_id
from clinic_queue_service.repositories.user_repository import get_user_by_id
from clinic_queue_service.schemas.appointment_schema import CreateAppointmentSchema
from clinic_queue_service.websocket.connection_manager import queue_connection_manager


QUEUE_UPDATED_EVENT = {"event": "QUEUE_UPDATED"}


def schedule_queue_broadcast(background_tasks: BackgroundTasks | None) -> None:
    """Schedule a realtime queue update event after HTTP work completes."""
    if background_tasks:
        background_tasks.add_task(queue_connection_manager.broadcast, QUEUE_UPDATED_EVENT)


def create_appointment(
    db: Session,
    payload: CreateAppointmentSchema,
    current_user: User,
    background_tasks: BackgroundTasks | None = None,
) -> Appointment:
    """Create a queue appointment after validating linked records exist."""
    _ = current_user

    patient = get_patient_by_id(db, payload.patient_id)
    if not patient:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Patient not found",
        )

    doctor = get_user_by_id(db, payload.doctor_id)
    if not doctor:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Doctor not found",
        )

    appointment = appointment_repository.create_appointment(db, payload)
    schedule_queue_broadcast(background_tasks)

    return appointment


def get_appointments(db: Session) -> list[Appointment]:
    """Return appointments for queue dashboards and operational views."""
    return appointment_repository.get_appointments(db)


def update_appointment_status(
    db: Session,
    appointment_id: int,
    new_status: AppointmentStatus,
    background_tasks: BackgroundTasks | None = None,
) -> Appointment:
    """Move an appointment to a new lifecycle status."""
    appointment = appointment_repository.get_appointment_by_id(db, appointment_id)
    if not appointment:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Appointment not found",
        )

    updated_appointment = appointment_repository.update_appointment_status(
        db,
        appointment=appointment,
        status=new_status,
    )
    schedule_queue_broadcast(background_tasks)

    return updated_appointment
