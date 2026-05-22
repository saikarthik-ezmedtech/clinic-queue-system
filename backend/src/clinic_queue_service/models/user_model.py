from datetime import datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import DateTime, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from clinic_queue_service.db.base import Base

if TYPE_CHECKING:
    from clinic_queue_service.models.appointment_model import Appointment
    from clinic_queue_service.models.patient_model import Patient


class User(Base):
    """Clinic staff or doctor account used for authenticated API access."""

    __tablename__ = "users"

    # Primary database identifier for each user row.
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # Login email. Unique prevents duplicate accounts; index speeds lookup.
    email: Mapped[str] = mapped_column(String(255), unique=True, index=True, nullable=False)

    # Bcrypt-hashed password. Plain-text passwords must never be stored.
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)

    # Authorization role, for example: admin, receptionist, doctor.
    role: Mapped[str] = mapped_column(String(50), nullable=False)

    # UTC creation timestamp for auditing and operational troubleshooting.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # Patients created by this staff user.
    patients: Mapped[list["Patient"]] = relationship("Patient", back_populates="created_by_user")

    # Appointments where this user is assigned as the doctor.
    doctor_appointments: Mapped[list["Appointment"]] = relationship(
        "Appointment",
        back_populates="doctor",
    )
