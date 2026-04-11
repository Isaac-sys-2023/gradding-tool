import uuid
from sqlalchemy import String, Float, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from app.models.base import CreatedAtMixin, UpdatedAtMixin

class Assignment(Base, CreatedAtMixin, UpdatedAtMixin):
    __tablename__ = "assignments"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    course_id: Mapped[str] = mapped_column(
        String, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False
    )
    phase_id: Mapped[str | None] = mapped_column(
        String, ForeignKey("phases.id", ondelete="SET NULL"), nullable=True
    )
    name: Mapped[str] = mapped_column(String, nullable=False)
    type: Mapped[str] = mapped_column(
        String, nullable=False
    )  # individual | group
    weight_pct: Mapped[float] = mapped_column(Float, nullable=False)
    due_date: Mapped[str | None] = mapped_column(Date, nullable=True)

    course: Mapped["Course"] = relationship(back_populates="assignments")
    phase: Mapped["Phase | None"] = relationship(back_populates="assignments")
    groups: Mapped[list["Group"]] = relationship(back_populates="assignment")
    requirements: Mapped[list["Requirement"]] = relationship(
        back_populates="assignment",
        foreign_keys="Requirement.assignment_id"
    )
    submission_statuses: Mapped[list["SubmissionStatus"]] = relationship(
        back_populates="assignment"
    )