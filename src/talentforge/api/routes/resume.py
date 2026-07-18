import os
import tempfile

from fastapi import APIRouter, File, HTTPException, UploadFile

from talentforge.schemas.resume import ResumeResponse
from talentforge.services.resume_parser import ResumeService

router = APIRouter(
    prefix="/admin/resume",
    tags=["HR Admin Resume"],
)

resumeService = ResumeService()

@router.post(
    "/parse_resume",
    response_model=ResumeResponse,
    summary="Upload and parse a resume PDF",
)
async def parse_resume(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are supported.",
        )

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as temp_file:
        temp_file.write(await file.read())
        temp_path = temp_file.name

    try:
        resume = resumeService.parse_resume(temp_path)

        return ResumeResponse(
            name=resume.name,
            email=resume.email,
            phone=resume.phone,
            experience=resume.experience,
            skills=resume.skills,
            education=resume.education,
        )

    finally:
        if os.path.exists(temp_path):
            os.remove(temp_path)