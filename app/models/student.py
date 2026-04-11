import uuid
from sqlalchemy import String, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from app.models.base import CreatedAtMixin

class Student(Base, CreatedAtMixin):
    __tablename__ = "students"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    course_id: Mapped[str] = mapped_column(
        String, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False
    )
    name: Mapped[str] = mapped_column(String, nullable=False)
    email: Mapped[str | None] = mapped_column(String, nullable=True)

    course: Mapped["Course"] = relationship(back_populates="students")
    group_memberships: Mapped[list["GroupMember"]] = relationship(
        back_populates="student"
    )
    grades: Mapped[list["Grade"]] = relationship(
        back_populates="student"
    )
    submission_statuses: Mapped[list["SubmissionStatus"]] = relationship(
        back_populates="student"
    )