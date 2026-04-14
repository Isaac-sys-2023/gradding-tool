from app.repositories.student_repository import StudentRepository
from app.exceptions.student import StudentNotFoundException, StudentNotInCourseException

class StudentService:
    def __init__(self, student_repository: StudentRepository):
        self.student_repository = student_repository
        
    async def get_student_by_id(self, student_id: str, course_id: str):
        student_exists = await self.student_repository.get_by_id(student_id)
        
        if not student_exists:
            raise StudentNotFoundException(f"Student with id {student_id} not found")
        
        if student_exists.course_id != course_id:
            raise StudentNotInCourseException(f"Student with id {student_id} does not belong to course with id {course_id}")
        
        return student_exists
    
    async def get_all_students_for_course(self, course_id: str):
        return await self.student_repository.get_all_by_course(course_id)
    
    async def create_student(self, student_data, course_id: str):
        return await self.student_repository.create(student_data, course_id)
    
    async def update_student(self, student_id: str, course_id: str, student_data):
        student_exists = await self.get_student_by_id(student_id, course_id)
        return await self.student_repository.update(student_exists, student_data)
    
    async def delete_student(self, student_id: str, course_id: str):
        student_exists = await self.get_student_by_id(student_id, course_id)
        return await self.student_repository.delete(student_exists)
    
    async def bulk_create_students(self, text: str, course_id: str):
        #TODO Implementar lógica para creación masiva de estudiantes
        pass
    
    async def bulk_create_students_from_csv(self, file, course_id: str):
        #TODO Implementar lógica para creación masiva de estudiantes a partir de un archivo CSV de Excel o Google Sheets
        pass