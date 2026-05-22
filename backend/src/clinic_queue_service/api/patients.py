from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from clinic_queue_service.core.dependencies import get_current_user
from clinic_queue_service.db.session import get_db_session
from clinic_queue_service.models.patient_model import Patient
from clinic_queue_service.models.user_model import User
from clinic_queue_service.schemas.patient_schema import CreatePatientSchema, PatientResponseSchema
from clinic_queue_service.services import patient_service

router = APIRouter(prefix="/patients", tags=["patients"])


@router.post("", response_model=PatientResponseSchema, status_code=201)
def create_patient(
    payload: CreatePatientSchema,
    db: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> Patient:
    """Create a patient record for the authenticated clinic user."""
    return patient_service.create_patient(db, payload, current_user)


@router.get("", response_model=list[PatientResponseSchema])
def get_patients(
    db: Session = Depends(get_db_session),
    current_user: User = Depends(get_current_user),
) -> list[Patient]:
    """List patients.

    current_user is injected to protect the route, even though this first list
    endpoint does not yet filter by role or creator.
    """
    _ = current_user
    return patient_service.get_patients(db)

