from dataclasses import dataclass, field
from pydantic import BaseModel

class ResumeResponse(BaseModel):
    name: str | None = None
    email: str | None = None
    phone: str | None = None
    skills: list[str] = []
    experience: int | None = None
    education: list[str] = []