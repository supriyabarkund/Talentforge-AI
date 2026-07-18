import re
from typing import Optional
from .base_tool import BaseTool
from talentforge.schemas.resume import ResumeResponse

class ResumeParserTool(BaseTool):
    """A tool for parsing resumes and extracting relevant information."""

    SUPPORTED_ACTIONS = {
        "parse_resume": ("parse_resume", ["text"]),
        # "extract_skills": ("extract_skills", ["text"]),
        # "extract_experience": ("extract_experience", ["text"]),
        # "extract_education": ("extract_education", ["text"]),
        # "extract_email": ("extract_email", ["text"]),
        # "extract_phone": ("extract_phone", ["text"]),
    }
    
    SKILLS = {
        "Python",
        "Java",
        "SQL",
        "AWS",
        "Docker",
        "Kubernetes",
        "React",
        "Spring Boot",
        "Ruby on Rails",
        "JavaScript",
    }

    EDUCATION = {
        "B.E",
        "B.Tech",
        "M.E",
        "M.Tech",
        "BCA",
        "MCA",
        "MBA",
        "PhD",
    }

    def parse_resume(self, text: str) -> ResumeResponse:
        resume = ResumeResponse(
            name=self.extract_name(text),
            email=self.extract_email(text),
            phone=self.extract_phone(text),
            skills=self.extract_skills(text),
            experience=self.extract_experience(text),
            education=self.extract_education(text),
        )
        return resume
    
    def extract_name(self, text: str) -> str | None:
        for line in text.splitlines():
            line = line.strip()

            if line:
                return line

        return None

    def extract_email(self, text: str) -> Optional[str]:
        emails = re.findall(r'[\w\.-]+@[\w\.-]+', text)
        return emails[0] if emails else None

    def extract_phone(self, text: str) -> Optional[str]:
        phones = re.findall(r'\d{10}', text)
        return phones[0] if phones else None

    def extract_skills(self, text: str) -> list[str]:
        found = []

        for skill in self.SKILLS:
            if skill.lower() in text.lower():
                found.append(skill)

        return sorted(found)

    def extract_experience(self, text: str) -> Optional[int]:
        match = re.search(r'(\d+)\+?\s+years?', text, re.IGNORECASE)

        if match:
            return int(match.group(1))

        return None

    def extract_education(self, text: str) -> list[str]:
        degrees = []

        for degree in self.EDUCATION:
            if degree.lower() in text.lower():
                degrees.append(degree)

        return sorted(degrees)

    def has_skill(self, text: str, skill: str) -> bool:
        return skill.lower() in text.lower()

    def count_skills(self, text: str) -> int:
        return len(self.extract_skills(text))

    def has_email(self, text: str) -> bool:
        return self.extract_email(text) is not None

    def has_phone(self, text: str) -> bool:
        return self.extract_phone(text) is not None

    def is_fresher(self, text: str) -> bool:
        experience = self.extract_experience(text)

        if experience is None:
            return True

        return experience == 0

    def is_experienced(self, text: str) -> bool:
        experience = self.extract_experience(text)

        return experience is not None and experience > 0