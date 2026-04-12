from fastapi import APIRouter
from typing import Annotated
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends, HTTPException, status
from app.services.course_service import CourseService 
from app.core.database import get_db
from app.repositories.course_repository import CourseRepository
from app.schemas.course import CourseCreate, CourseUpdate, CourseResponse
from typing import List
from app.exceptions.course import CourseNotFoundException

router = APIRouter()

async def get_course_service(
    db: Annotated[AsyncSession, Depends(get_db)]
) -> CourseService:
    repository = CourseRepository(db)
    return CourseService(repository)

course_not_found_exception = HTTPException(
    status_code=status.HTTP_404_NOT_FOUND,
    detail="Course not found or does not exist",
)

@router.get("", response_model=List[CourseResponse])
async def get_courses(
    service: Annotated[CourseService, Depends(get_course_service)]
):
    return await service.get_all_courses()

@router.get("/{course_id}", response_model=CourseResponse)
async def get_course_by_id(
    course_id: str,
    service: Annotated[CourseService, Depends(get_course_service)]
):
    try:
        return await service.get_course_by_id(course_id)
    except CourseNotFoundException:
        raise course_not_found_exception

@router.post("", response_model=CourseResponse, status_code=201)
async def create_course(
    service: Annotated[CourseService, Depends(get_course_service)],
    course_data: CourseCreate
):
    return await service.create_course(course_data)

@router.patch("/{course_id}", response_model=CourseResponse)
async def update_course(
    course_id: str,
    service: Annotated[CourseService, Depends(get_course_service)],
    course_data: CourseUpdate
):
    try:
        return await service.update_course(course_id, course_data)
    except CourseNotFoundException:
        raise course_not_found_exception


@router.delete("/{course_id}", status_code=204)
async def delete_course(
    course_id: str,
    service: Annotated[CourseService, Depends(get_course_service)]
):
    try:
        return await service.delete_course(course_id)
    except CourseNotFoundException:
        raise course_not_found_exception
