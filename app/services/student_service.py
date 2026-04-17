from app.repositories.student_repository import StudentRepository
from app.exceptions.student import StudentNotFoundException, StudentNotInCourseException
from app.schemas.student import StudentCreate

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
    
    async def bulk_create_students(self, students_data: list[StudentCreate], course_id: str):
        return await self.student_repository.bulk_create(students_data, course_id)
    
    async def bulk_create_students_from_text(self, text: str, course_id: str):
        """
        Parsea texto plano donde cada línea es un estudiante.
        Formato esperado: "Nombre Apellido, email@ejemplo.com"
        El email es opcional — "Nombre Apellido," o "Nombre Apellido" también son válidos.
        Líneas vacías se ignoran.
        """
        
        students_data = []
        
        for line in text.strip().split("\n"):
            line = line.strip()
            if not line:  
                continue
            
            parts = line.split(",", maxsplit=1)
            name = parts[0].strip()
            
            if not name:  
                continue
            
            email = parts[1].strip() if len(parts) > 1 and parts[1].strip() else None
            
            students_data.append(StudentCreate(name=name, email=email))
        
        if not students_data:
            raise ValueError("No se encontraron estudiantes válidos en el texto")
        
        return await self.bulk_create_students(students_data, course_id)
    
    async def bulk_create_students_from_file(self, file, course_id: str):
        #TODO Implementar lógica para creación masiva de estudiantes a partir de un archivo CSV de Excel o Google Sheets
        pass