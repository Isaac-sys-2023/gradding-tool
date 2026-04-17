from app.models.student import Student
from app.schemas.student import StudentCreate, StudentUpdate
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

class StudentRepository:
    def __init__(self, db: AsyncSession):
        self.db = db
        
    async def get_by_id(self, student_id: str) -> Student | None:
        result = await self.db.execute(select(Student).where(Student.id == student_id))
        return result.scalar_one_or_none()
    
    async def get_all_by_course(self, course_id: str) -> list[Student]:
        result = await self.db.execute(select(Student).where(Student.course_id == course_id))
        return result.scalars().all()
    
    async def create(self, student_data: StudentCreate, course_id: str) -> Student:
        new_student = Student(**student_data.model_dump(), course_id=course_id)
        self.db.add(new_student)
        await self.db.commit()
        await self.db.refresh(new_student)
        return new_student
    
    async def update(self, student: Student, student_data: StudentUpdate) -> Student:
        for key, value in student_data.model_dump(exclude_unset=True).items():
            setattr(student, key, value)
        await self.db.commit()
        await self.db.refresh(student)
        return student
    
    async def delete(self, student: Student):
        await self.db.delete(student)
        await self.db.commit()
        
    async def bulk_create(self, students_data: list[StudentCreate], course_id: str) -> list[Student]:
        new_students = [Student(**data.model_dump(), course_id=course_id) for data in students_data]
        self.db.add_all(new_students)
        await self.db.commit()
        for student in new_students:
            await self.db.refresh(student)
        return new_students