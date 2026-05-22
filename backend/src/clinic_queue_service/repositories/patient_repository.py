from sqlalchemy import select
from sqlalchemy.orm import Session

from clinic_queue_service.models.patient_model import Patient
from clinic_queue_service.schemas.patient_schema import CreatePatientSchema


def create_patient(db: Session, *, payload: CreatePatientSchema, created_by: int) -> Patient:
    """Persist a new patient row.

    The repository only handles database work; it receives the already-decided
    creator id from the service layer.
    """
    patient = Patient(
        first_name=payload.first_name.strip(),
        last_name=payload.last_name.strip(),
        phone=payload.phone.strip(),
        dob=payload.dob,
        gender=payload.gender.strip().lower(),
        created_by=created_by,
    )

    db.add(patient)
    db.commit()
    db.refresh(patient)

    return patient


def get_patient_by_id(db: Session, patient_id: int) -> Patient | None:
    """Fetch one patient by primary key."""
    statement = select(Patient).where(Patient.id == patient_id)
    return db.scalars(statement).first()


def get_patients(db: Session) -> list[Patient]:
    """Return patients ordered by newest first."""
    statement = select(Patient).order_by(Patient.created_at.desc())
    return list(db.scalars(statement).all())
