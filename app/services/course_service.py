from app.repositories.course_repository import CourseRepository
from app.exceptions.course import CourseNotFoundException

class CourseService:
    def __init__(self, course_repository: CourseRepository):
        self.course_repository = course_repository
        
    def get_course(self, course_id: str):
        course_exists = self.course_repository.get_by_id(course_id)
        
        if not course_exists:
            raise CourseNotFoundException(f"Course with id {course_id} not found")
        
        return course_exists
    
    def get_all_courses(self):
        return self.course_repository.get_all()
    
    def create_course(self, course_data):
        return self.course_repository.create(course_data)
    
    def update_course(self, course_id: str, course_data):
        course_exists = self.get_course(course_id)
        return self.course_repository.update(course_exists, course_data)
    
    def delete_course(self, course_id: str):
        course_exists = self.get_course(course_id)
        return self.course_repository.delete(course_exists)