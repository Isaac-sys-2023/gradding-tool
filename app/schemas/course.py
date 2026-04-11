from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import date, datetime

class CourseBase(BaseModel):
    name: str
    description: Optional[str] = Field(None, max_length=500)
    start_date: date
    end_date: Optional[date] = Field(None, description="End date of the course")

class CourseCreate(CourseBase):
    pass
    
class CourseResponse(BaseModel, CourseBase):
    id: str    
    created_at: datetime
    updated_at: datetime
    
    model_config = ConfigDict(from_attributes=True)

# Suponiendo que use PATCH
class CourseUpdate(CourseBase):
    name: Optional[str] = None
    start_date: Optional[date] = None
    
    model_config = ConfigDict(from_attributes=True)