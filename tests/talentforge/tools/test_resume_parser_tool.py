import pytest

from talentforge.tools.resume_parser_tool import ResumeParserTool

@pytest.fixture
def parser():
    return ResumeParserTool()


@pytest.fixture
def sample_resume():
    return """
John Doe

Email: john@gmail.com

Phone: 9876543210

Experience: 5 years

Skills:
Python
Java
AWS
Docker
SQL

Education:
B.Tech
M.Tech
"""


def test_extract_email(parser, sample_resume):
    assert parser.extract_email(sample_resume) == "john@gmail.com"


def test_extract_phone(parser, sample_resume):
    assert parser.extract_phone(sample_resume) == "9876543210"


def test_extract_skills(parser, sample_resume):
    skills = parser.extract_skills(sample_resume)

    assert "Python" in skills
    assert "Java" in skills
    assert "AWS" in skills


def test_extract_experience(parser, sample_resume):
    assert parser.extract_experience(sample_resume) == 5


def test_extract_education(parser, sample_resume):
    education = parser.extract_education(sample_resume)

    assert "B.Tech" in education
    assert "M.Tech" in education


def test_has_skill(parser, sample_resume):
    assert parser.has_skill(sample_resume, "Python")
    assert not parser.has_skill(sample_resume, "Go")


def test_count_skills(parser, sample_resume):
    assert parser.count_skills(sample_resume) == 5


def test_has_email(parser, sample_resume):
    assert parser.has_email(sample_resume)


def test_has_phone(parser, sample_resume):
    assert parser.has_phone(sample_resume)


def test_is_experienced(parser, sample_resume):
    assert parser.is_experienced(sample_resume)


def test_is_fresher():
    parser = ResumeParserTool()

    resume = """
Experience: 0 years
"""

    assert parser.is_fresher(resume)


def test_parse_resume(parser, sample_resume):
    resume = parser.parse_resume(sample_resume)

    assert resume.email == "john@gmail.com"
    assert resume.phone == "9876543210"
    assert resume.experience == 5
    assert "Python" in resume.skills
    assert "B.Tech" in resume.education