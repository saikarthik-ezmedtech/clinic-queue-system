from datetime import date, datetime, timezone
from typing import TYPE_CHECKING

from sqlalchemy import Date, DateTime, ForeignKey, Integer, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from clinic_queue_service.db.base import Base

if TYPE_CHECKING:
    from clinic_queue_service.models.appointment_model import Appointment


class Patient(Base):
    """Patient demographic record managed by authenticated clinic staff."""

    __tablename__ = "patients"

    # Primary database identifier for each patient row.
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)

    # Patient's given name, used for display and queue workflows.
    first_name: Mapped[str] = mapped_column(String(100), nullable=False)

    # Patient's family name, used with first_name to identify the patient.
    last_name: Mapped[str] = mapped_column(String(100), nullable=False)

    # Contact phone number for clinic communication and follow-up.
    phone: Mapped[str] = mapped_column(String(30), nullable=False, index=True)

    # Date of birth, stored as a date rather than text for accurate filtering.
    dob: Mapped[date] = mapped_column(Date, nullable=False)

    # Patient gender value as supplied by the clinic workflow.
    gender: Mapped[str] = mapped_column(String(30), nullable=False)

    # User id of the staff member who created this patient record.
    created_by: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False, index=True)

    # UTC creation timestamp for auditing and operational troubleshooting.
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        default=lambda: datetime.now(timezone.utc),
        nullable=False,
    )

    # SQLAlchemy relationship back to the user who created the patient.
    created_by_user = relationship("User", back_populates="patients")

    # Queue appointments associated with this patient.
    appointments: Mapped[list["Appointment"]] = relationship(
        "Appointment",
        back_populates="patient",
    )
