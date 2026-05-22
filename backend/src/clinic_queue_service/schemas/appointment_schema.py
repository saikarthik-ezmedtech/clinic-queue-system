from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from clinic_queue_service.models.appointment_model import AppointmentStatus


class CreateAppointmentSchema(BaseModel):
    """Request body for creating a queue appointment."""

    patient_id: int = Field(..., gt=0, examples=[1])
    doctor_id: int = Field(..., gt=0, examples=[1])
    priority: int = Field(default=0, ge=0, examples=[0])


class UpdateAppointmentStatusSchema(BaseModel):
    """Request body for changing an appointment's queue status."""

    status: AppointmentStatus


class AppointmentResponseSchema(BaseModel):
    """Appointment fields returned by the API."""

    id: int
    patient_id: int
    doctor_id: int
    status: AppointmentStatus
    priority: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

