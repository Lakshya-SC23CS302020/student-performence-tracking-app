from pydantic import BaseModel, Field
from typing import Optional, Literal

class Subjects(BaseModel):
    physics: Optional[float] = None
    chemistry: Optional[float] = None
    maths: Optional[float] = None
    biology: Optional[float] = None
    accountancy: Optional[float] = None
    business_studies: Optional[float] = None
    economics: Optional[float] = None
    history: Optional[float] = None
    political_science: Optional[float] = None
    geography: Optional[float] = None
    sociology: Optional[float] = None
    english: Optional[float] = None

class StudentBase(BaseModel):
    student_name: str
    roll_no: str
    student_class: Literal["10", "12"] = Field(alias="class")
    stream: Literal["PCM", "PCB", "Commerce", "Arts", "General"]
    board: Literal["CBSE"] = "CBSE"
    gender: str = Field(pattern="^(Male|Female|Other)$")
    
    study_hours_per_day: float
    attendance_percentage: float
    
    fa1_marks: float
    midterm_marks: float
    preboard_marks: float
    previous_class_marks: float
    
    subjects: Subjects
    
    class Config:
        populate_by_name = True

class StudentCreate(StudentBase):
    pass

class StudentUpdate(StudentBase):
    pass

class StudentInDB(StudentBase):
    overall_percentage: float
    predicted_board_percentage: float
    risk_level: Literal["Low", "Medium", "High"]
    
class StudentResponse(StudentInDB):
    pass
