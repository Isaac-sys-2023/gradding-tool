from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime
from pydantic import EmailStr

class StudentBase(BaseModel):
    name: str
    email: Optional[EmailStr] = Field(None, description="The student's email address")
    
class StudentCreate(StudentBase):
    pass
    
class StudentResponse(StudentBase):
    id: str    
    course_id: str
    created_at: datetime    
    model_config = ConfigDict(from_attributes=True)

class StudentUpdate(StudentBase):
    name: Optional[str] = None    
    model_config = ConfigDict(from_attributes=True)