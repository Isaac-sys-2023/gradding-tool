from fastapi import FastAPI
from app.core.config import settings
from starlette.middleware.sessions import SessionMiddleware
from app.api.auth import router as auth_router
from app.api.course import router as course_router
from app.api.students import router as student_router

app = FastAPI(
    title="Grading Tool",
    version="0.1.0",
    docs_url="/docs" if settings.APP_ENV == "development" else None,
)

app.add_middleware(SessionMiddleware, secret_key=settings.SECRET_KEY)

app.include_router(auth_router, prefix="/auth", tags=["auth"])
app.include_router(course_router, prefix="/courses", tags=["courses"])
app.include_router(student_router, prefix="/courses", tags=["students"])

@app.get("/health")
def health_check():
    return {"status": "ok", "env": settings.APP_ENV}