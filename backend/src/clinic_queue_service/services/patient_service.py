from sqlalchemy.orm import Session

from clinic_queue_service.models.patient_model import Patient
from clinic_queue_service.models.user_model import User
from clinic_queue_service.repositories import patient_repository
from clinic_queue_service.schemas.patient_schema import CreatePatientSchema


def create_patient(db: Session, payload: CreatePatientSchema, current_user: User) -> Patient:
    """Create a patient and attach the authenticated user's id as creator."""
    return patient_repository.create_patient(
        db,
        payload=payload,
        created_by=current_user.id,
    )


def get_patients(db: Session) -> list[Patient]:
    """Return patient records for clinic staff views."""
    return patient_repository.get_patients(db)

