from app.repositories.course_repository import CourseRepository
from app.exceptions.course import CourseNotFoundException

class CourseService:
    def __init__(self, course_repository: CourseRepository):
        self.course_repository = course_repository
        
    async def get_course_by_id(self, course_id: str):
        course_exists = await self.course_repository.get_by_id(course_id)
        
        if not course_exists:
            raise CourseNotFoundException(f"Course with id {course_id} not found")
        
        return course_exists
    
    async def get_all_courses(self):
        return await self.course_repository.get_all()
    
    async def create_course(self, course_data):
        return await self.course_repository.create(course_data)
    
    async def update_course(self, course_id: str, course_data):
        course_exists = await self.get_course_by_id(course_id)
        return await self.course_repository.update(course_exists, course_data)
    
    async def delete_course(self, course_id: str):
        course_exists = await self.get_course_by_id(course_id)
        return await self.course_repository.delete(course_exists)