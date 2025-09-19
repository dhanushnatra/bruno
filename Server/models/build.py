from pydantic import BaseModel
from typing import Optional



class Experience(BaseModel):
    
    company: str
    role: str
    start_date: str
    end_date: Optional[str]
    description: Optional[str]
class Education(BaseModel):
    institution: str
    degree: str
    field: str
    grade: Optional[str]
    start_date: str
    end_date: Optional[str]
class Skill(BaseModel):
    name: str
    level: Optional[str]
    certifications: Optional[list[str]]

class Project(BaseModel):
    title: str
    description: Optional[str]
    link: Optional[str]



class ResumeTemplate(BaseModel):
    name: str
    description: Optional[str]
    template_file: str

class PersonalInfo(BaseModel):
    name: str
    role: str
    email: str
    phone: Optional[str]
    
class BuildRequest(BaseModel):
    personal_info: PersonalInfo
    experiences: Optional[list[Experience]]
    education: Optional[list[Education]]
    skills: Optional[list[str]]
    projects: Optional[list[Project]]
    achievements: Optional[list[str]]