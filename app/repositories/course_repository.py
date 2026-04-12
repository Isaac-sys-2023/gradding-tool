from app.models.course import Course
from app.schemas.course import CourseCreate, CourseUpdate
from sqlalchemy.orm import Session

class CourseRepository:
    def __init__(self, db: Session):
        self.db = db

    def get_by_id(self, course_id: str) -> Course | None:
        return self.db.query(Course).filter(Course.id == course_id).first()
        
    def get_all(self) -> list[Course]:
        return self.db.query(Course).all()

    def create(self, course_data: CourseCreate) -> Course:
        new_course = Course(**course_data.model_dump())
        self.db.add(new_course)
        self.db.commit()
        self.db.refresh(new_course)
        
        return new_course

    def update(self, course: Course, course_data: CourseUpdate) -> Course:
        for key, value in course_data.model_dump(exclude_unset=True).items():
            setattr(course, key, value)
        self.db.commit()
        self.db.refresh(course)
        return course

    def delete(self, course: Course):
        self.db.delete(course)
        self.db.commit()