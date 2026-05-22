from sqlalchemy import select
from sqlalchemy.orm import Session

from clinic_queue_service.models.appointment_model import Appointment, AppointmentStatus
from clinic_queue_service.schemas.appointment_schema import CreateAppointmentSchema


def create_appointment(db: Session, payload: CreateAppointmentSchema) -> Appointment:
    """Persist a new appointment with default WAITING queue status."""
    appointment = Appointment(
        patient_id=payload.patient_id,
        doctor_id=payload.doctor_id,
        priority=payload.priority,
        status=AppointmentStatus.WAITING.value,
    )

    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    return appointment


def get_appointment_by_id(db: Session, appointment_id: int) -> Appointment | None:
    """Fetch one appointment by id."""
    statement = select(Appointment).where(Appointment.id == appointment_id)
    return db.scalars(statement).first()


def get_appointments(db: Session) -> list[Appointment]:
    """Return appointments in queue-friendly order.

    Waiting and high-priority rows are easiest to consume when the newest query
    is already sorted by status, priority, and creation time.
    """
    statement = select(Appointment).order_by(
        Appointment.status.asc(),
        Appointment.priority.desc(),
        Appointment.created_at.asc(),
    )
    return list(db.scalars(statement).all())


def update_appointment_status(
    db: Session,
    *,
    appointment: Appointment,
    status: AppointmentStatus,
) -> Appointment:
    """Update an appointment status and return the refreshed row."""
    appointment.status = status.value

    db.add(appointment)
    db.commit()
    db.refresh(appointment)

    return appointment

