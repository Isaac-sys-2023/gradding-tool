from fastapi import APIRouter
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, HTTPException, status
from app.services.student_service import StudentService 
from app.core.database import get_db
from app.repositories.student_repository import StudentRepository
from app.schemas.student import StudentCreate, StudentUpdate, StudentResponse, StudentBulkCreateFromText, StudentBulkCreateFromJSON
from typing import List
from app.exceptions.student import StudentNotFoundException, StudentNotInCourseException

router = APIRouter(prefix="/{course_id}/students")

async def get_student_service(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> StudentService:
    repository = StudentRepository(db)
    return StudentService(repository)

student_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Student not found or does not exist",
)

student_not_in_course_exception = HTTPException(
    status_code=status.HTTP_403_FORBIDDEN,
    detail="Student does not belong to the specified course",
)

@router.get("", response_model=List[StudentResponse])
async def get_all_students_for_course(
    course_id: str,
    service: Annotated[StudentService, Depends(get_student_service)]
):
    return await service.get_all_students_for_course(course_id)

@router.get("/{student_id}", response_model=StudentResponse)
async def get_student_by_id(
    course_id: str,
    student_id: str,
    service: Annotated[StudentService, Depends(get_student_service)]
):
    try:
        return await service.get_student_by_id(student_id, course_id)
    except StudentNotFoundException:
        raise student_not_found_exception
    except StudentNotInCourseException:
        raise student_not_in_course_exception

@router.post("", response_model=StudentResponse, status_code=201)
async def create_student(
    course_id: str,
    student_data: StudentCreate,
    service: Annotated[StudentService, Depends(get_student_service)]
):
    return await service.create_student(student_data, course_id)

@router.patch("/{student_id}", response_model=StudentResponse)
async def update_student(
    course_id: str,
    student_id: str,
    student_data: StudentUpdate,
    service: Annotated[StudentService, Depends(get_student_service)]
):
    try:
        return await service.update_student(student_id, course_id, student_data)
    except StudentNotFoundException:
        raise student_not_found_exception
    except StudentNotInCourseException:
        raise student_not_in_course_exception


@router.delete("/{student_id}", status_code=204)
async def delete_student(
    course_id: str,
    student_id: str,
    service: Annotated[StudentService, Depends(get_student_service)]
):
    try:
        return await service.delete_student(student_id, course_id)
    except StudentNotFoundException:
        raise student_not_found_exception
    except StudentNotInCourseException:
        raise student_not_in_course_exception
    

@router.post("/import/text", status_code=201, response_model=List[StudentResponse])
async def import_students_from_text(
    course_id: str,
    body: StudentBulkCreateFromText,
    service: Annotated[StudentService, Depends(get_student_service)]
):
    """Importa estudiantes desde texto plano. Una línea por estudiante: 'Nombre, email'"""
    try:
        return await service.bulk_create_students_from_text(body.text, course_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.post("/import/json", status_code=201, response_model=List[StudentResponse])
async def import_students_from_json(
    course_id: str,
    body: StudentBulkCreateFromJSON,
    service: Annotated[StudentService, Depends(get_student_service)]
):
    """Importa estudiantes desde JSON. Lista de objetos con name y email opcional."""
    try:
        return await service.bulk_create_students(body.students, course_id)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))