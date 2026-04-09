from app.models.user import User
from app.models.course import Course, CourseTeacher
from app.models.phase import Phase
from app.models.student import Student
from app.models.assignment import Assignment
from app.models.group import Group, GroupMember
from app.models.requirement import Requirement
from app.models.grade import Grade
from app.models.submission_status import SubmissionStatus

__all__ = [
    "User",
    "Course",
    "CourseTeacher",
    "Phase",
    "Student",
    "Assignment",
    "Group",
    "GroupMember",
    "Requirement",
    "Grade",
    "SubmissionStatus",
]