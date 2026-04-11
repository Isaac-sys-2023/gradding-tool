import uuid
from sqlalchemy import String, Float, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from app.models.base import CreatedAtMixin, UpdatedAtMixin

class Grade(Base, CreatedAtMixin, UpdatedAtMixin):
    __tablename__ = "grades"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    requirement_id: Mapped[str] = mapped_column(
        String, ForeignKey("requirements.id", ondelete="CASCADE"), nullable=False
    )
    student_id: Mapped[str | None] = mapped_column(
        String, ForeignKey("students.id", ondelete="CASCADE"), nullable=True
    )
    group_id: Mapped[str | None] = mapped_column(
        String, ForeignKey("groups.id", ondelete="CASCADE"), nullable=True
    )
    score: Mapped[float] = mapped_column(Float, nullable=False, default=0.0)

    requirement: Mapped["Requirement"] = relationship(back_populates="grades")
    student: Mapped["Student | None"] = relationship(back_populates="grades")
    group: Mapped["Group | None"] = relationship(back_populates="grades")