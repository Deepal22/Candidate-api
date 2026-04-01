from pydantic import BaseModel, EmailStr
from typing import Literal

class CandidateCreate(BaseModel):
    name: str
    email: EmailStr
    skill: str
    status: Literal["applied", "interview", "selected", "rejected"]

class CandidateStatusUpdate(BaseModel):
    status: Literal["applied", "interview", "selected", "rejected"]