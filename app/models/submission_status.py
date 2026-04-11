import uuid
from sqlalchemy import String, ForeignKey, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from app.models.base import CreatedAtMixin, UpdatedAtMixin

class SubmissionStatus(Base, CreatedAtMixin, UpdatedAtMixin):
    __tablename__ = "submission_statuses"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    assignment_id: Mapped[str] = mapped_column(
        String, ForeignKey("assignments.id", ondelete="CASCADE"), nullable=False
    )
    student_id: Mapped[str | None] = mapped_column(
        String, ForeignKey("students.id", ondelete="CASCADE"), nullable=True
    )
    group_id: Mapped[str | None] = mapped_column(
        String, ForeignKey("groups.id", ondelete="CASCADE"), nullable=True
    )
    status: Mapped[str] = mapped_column(
        String, nullable=False, default="pending"
    )  # pending | reviewed | not_submitted
    reviewed_at: Mapped[str | None] = mapped_column(DateTime, nullable=True)

    assignment: Mapped["Assignment"] = relationship(
        back_populates="submission_statuses"
    )
    student: Mapped["Student | None"] = relationship(
        back_populates="submission_statuses"
    )
    group: Mapped["Group | None"] = relationship(
        back_populates="submission_statuses"
    )