from datetime import date, datetime

from pydantic import BaseModel, ConfigDict, Field


class CreatePatientSchema(BaseModel):
    """Request body for creating a patient record."""

    first_name: str = Field(..., min_length=1, max_length=100, examples=["Anita"])
    last_name: str = Field(..., min_length=1, max_length=100, examples=["Rao"])
    phone: str = Field(..., min_length=5, max_length=30, examples=["9876543210"])
    dob: date = Field(..., examples=["1990-05-12"])
    gender: str = Field(..., min_length=1, max_length=30, examples=["female"])


class PatientResponseSchema(BaseModel):
    """Patient fields returned by the API."""

    id: int
    first_name: str
    last_name: str
    phone: str
    dob: date
    gender: str
    created_by: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

