from datetime import datetime, timezone
from enum import Enum
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from clinic_queue_service.db.base import Base

if TYPE_CHECKING:
    from clinic_queue_service.models.patient_model import Patient
    from clinic_queue_service.models.user_model import User


class AppointmentStatus(str, Enum):
    """Allowed appointment states for the clinic queue lifecycle."""

    WAITING = "WAITING"
    IN_CONSULTATION = "IN_CONSULTATION"
    COMPLETED = "COMPLETED"
    CANCELLED = "CANCELLED"


class Appointment(Base):
    """Queue entry connecting one patient to one doctor."""

    __tablename__ = "appointments"

    # Primary database identifier for each appointment row.
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # Patient waiting for the consultation.
    patient_id: Mapped[int] = mapped_column(ForeignKey("patients.id"), nullable=False, index=True)

    # Doctor assigned to this appointment. Doctors are stored in the users table.
    doctor_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)

    # Current queue lifecycle state. New appointments start as WAITING.
    status: Mapped[str] = mapped_column(
        String(30),
        default=AppointmentStatus.WAITING.value,
        nullable=False,
        index=True,
    )

    # Higher priority appointments can be surfaced first in queue views.
    priority: Mapped[int] = mapped_column(Integer, default=0, nullable=False, index=True)

    # UTC creation timestamp used to order patients within the queue.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Patient relationship for joining appointment data with demographics.
    patient: Mapped["Patient"] = relationship("Patient", back_populates="appointments")

    # Doctor relationship for joining appointment data with the assigned user.
    doctor: Mapped["User"] = relationship("User", back_populates="doctor_appointments")

