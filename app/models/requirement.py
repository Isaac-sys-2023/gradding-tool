import uuid
from sqlalchemy import String, Integer, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from app.models.base import CreatedAtMixin, UpdatedAtMixin

class Requirement(Base, CreatedAtMixin, UpdatedAtMixin):
    __tablename__ = "requirements"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    assignment_id: Mapped[str] = mapped_column(
        String, ForeignKey("assignments.id", ondelete="CASCADE"), nullable=False
    )
    parent_id: Mapped[str | None] = mapped_column(
        String, ForeignKey("requirements.id", ondelete="CASCADE"), nullable=True
    )
    name: Mapped[str] = mapped_column(String, nullable=False)
    max_score: Mapped[int] = mapped_column(Integer, nullable=False)
    input_type: Mapped[str] = mapped_column(
        String, nullable=False
    )  # checkbox | numeric
    individual_in_group: Mapped[bool] = mapped_column(
        Boolean, nullable=False, default=False
    )
    order_index: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

    assignment: Mapped["Assignment"] = relationship(
        back_populates="requirements",
        foreign_keys=[assignment_id]
    )
    parent: Mapped["Requirement | None"] = relationship(
        back_populates="children",
        remote_side="Requirement.id"
    )
    children: Mapped[list["Requirement"]] = relationship(
        back_populates="parent"
    )
    grades: Mapped[list["Grade"]] = relationship(back_populates="requirement")