from app.models.course import Course
from app.schemas.course import CourseCreate, CourseUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

class CourseRepository:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_by_id(self, course_id: str) -> Course | None:
        result = await self.db.execute(select(Course).where(Course.id == course_id))
        return result.scalar_one_or_none()
        
    async def get_all(self) -> list[Course]:
        result = await self.db.execute(select(Course))
        return result.scalars().all()

    async def create(self, course_data: CourseCreate) -> Course:
        new_course = Course(**course_data.model_dump())
        self.db.add(new_course)
        await self.db.commit()
        await self.db.refresh(new_course)
        
        return new_course

    async def update(self, course: Course, course_data: CourseUpdate) -> Course:
        for key, value in course_data.model_dump(exclude_unset=True).items():
            setattr(course, key, value)
        await self.db.commit()
        await self.db.refresh(course)
        return course

    async def delete(self, course: Course):
        await self.db.delete(course)
        await self.db.commit()