import uuid
from sqlalchemy import String, Text, Date, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship
from app.core.database import Base
from app.models.base import CreatedAtMixin, UpdatedAtMixin

class Course(Base, CreatedAtMixin, UpdatedAtMixin):
    __tablename__ = "courses"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    name: Mapped[str] = mapped_column(String, nullable=False)
    description: Mapped[str | None] = mapped_column(Text, nullable=True)
    start_date: Mapped[str | None] = mapped_column(Date, nullable=True)
    end_date: Mapped[str | None] = mapped_column(Date, nullable=True)

    teachers: Mapped[list["CourseTeacher"]] = relationship(
        back_populates="course"
    )
    students: Mapped[list["Student"]] = relationship(
        back_populates="course"
    )
    phases: Mapped[list["Phase"]] = relationship(
        back_populates="course"
    )
    assignments: Mapped[list["Assignment"]] = relationship(
        back_populates="course"
    )


class CourseTeacher(Base, CreatedAtMixin):
    __tablename__ = "course_teachers"

    id: Mapped[str] = mapped_column(
        String, primary_key=True, default=lambda: str(uuid.uuid4())
    )
    course_id: Mapped[str] = mapped_column(
        String, ForeignKey("courses.id", ondelete="CASCADE"), nullable=False
    )
    user_id: Mapped[str] = mapped_column(
        String, ForeignKey("users.id", ondelete="CASCADE"), nullable=False
    )
    role: Mapped[str] = mapped_column(
        String, nullable=False, default="owner"
    )  # owner | collaborator

    course: Mapped["Course"] = relationship(back_populates="teachers")
    user: Mapped["User"] = relationship(back_populates="course_memberships")