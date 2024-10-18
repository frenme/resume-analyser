from fastapi import FastAPI, File, UploadFile, Form, HTTPException
from fastapi.responses import JSONResponse
from pydantic import BaseModel
from typing import Optional, List
import tempfile
import os
from pathlib import Path

from ..core.analyzer import ResumeAnalyzer
from ..core.models import JobDescription
from ..utils.validators import validate_pdf_file
from ..utils.logger import logger


app = FastAPI(
    title="Resume Analyzer API",
    description="AI-powered resume analysis and job matching service",
    version="1.0.0"
)

analyzer = ResumeAnalyzer()


class JobDescriptionRequest(BaseModel):
    title: str
    description: str
    required_skills: List[str] = []
    experience_required: int = 0


class AnalysisResponse(BaseModel):
    overall_rating: str
    job_match_score: float
    skills_found: List[str]
    experience_years: int
    skills_match: dict = {}
    missing_skills: List[str] = []
    recommendations: List[str] = []
    contact_info: dict = {}


@app.get("/")
async def root():
    return {"message": "Resume Analyzer API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy", "version": "1.0.0"}


@app.post("/analyze", response_model=AnalysisResponse)
async def analyze_resume(
    file: UploadFile = File(...),
    job_title: Optional[str] = Form(None),
    job_description: Optional[str] = Form(None),
    required_skills: Optional[str] = Form(None),
    experience_required: Optional[int] = Form(0)
):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_file_path = tmp_file.name
        
        job_desc = None
        if job_title or job_description:
            skills_list = []
            if required_skills:
                skills_list = [skill.strip() for skill in required_skills.split(',')]
            
            job_desc = JobDescription(
                title=job_title or "Job Position",
                description=job_description or "",
                required_skills=skills_list,
                experience_required=experience_required or 0
            )
        
        result = analyzer.analyze_resume(tmp_file_path, job_desc)
        
        os.unlink(tmp_file_path)
        
        if not result:
            raise HTTPException(status_code=400, detail="Could not analyze the resume")
        
        return AnalysisResponse(
            overall_rating=result.overall_rating,
            job_match_score=result.job_match_score,
            skills_found=result.resume.skills,
            experience_years=result.resume.experience_years,
            skills_match=result.skills_match,
            missing_skills=result.missing_skills,
            recommendations=result.recommendations,
            contact_info=result.resume.contact_info
        )
    
    except Exception as e:
        if 'tmp_file_path' in locals() and os.path.exists(tmp_file_path):
            os.unlink(tmp_file_path)
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


@app.post("/analyze-with-job", response_model=AnalysisResponse)
async def analyze_resume_with_job(
    file: UploadFile = File(...),
    job_description: JobDescriptionRequest = None
):
    if not file.filename.endswith('.pdf'):
        raise HTTPException(status_code=400, detail="Only PDF files are supported")
    
    try:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            content = await file.read()
            tmp_file.write(content)
            tmp_file_path = tmp_file.name
        
        job_desc = None
        if job_description:
            job_desc = JobDescription(
                title=job_description.title,
                description=job_description.description,
                required_skills=job_description.required_skills,
                experience_required=job_description.experience_required
            )
        
        result = analyzer.analyze_resume(tmp_file_path, job_desc)
        
        os.unlink(tmp_file_path)
        
        if not result:
            raise HTTPException(status_code=400, detail="Could not analyze the resume")
        
        return AnalysisResponse(
            overall_rating=result.overall_rating,
            job_match_score=result.job_match_score,
            skills_found=result.resume.skills,
            experience_years=result.resume.experience_years,
            skills_match=result.skills_match,
            missing_skills=result.missing_skills,
            recommendations=result.recommendations,
            contact_info=result.resume.contact_info
        )
    
    except Exception as e:
        if 'tmp_file_path' in locals() and os.path.exists(tmp_file_path):
            os.unlink(tmp_file_path)
        raise HTTPException(status_code=500, detail=f"Analysis failed: {str(e)}")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)