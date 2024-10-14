from typing import Optional
from .pdf_parser import PDFParser
from .text_processor import TextProcessor
from .skills_extractor import SkillsExtractor
from .models import Resume, JobDescription, AnalysisResult
from ..utils.logger import logger


class ResumeAnalyzer:
    def __init__(self):
        self.pdf_parser = PDFParser()
        self.text_processor = TextProcessor()
        self.skills_extractor = SkillsExtractor()
    
    def analyze_resume(self, pdf_path: str, job_description: Optional[JobDescription] = None) -> Optional[AnalysisResult]:
        try:
            logger.info(f"Starting analysis of resume: {pdf_path}")
            
            text = self.pdf_parser.extract_text(pdf_path)
            if not text:
                logger.error(f"Could not extract text from PDF: {pdf_path}")
                return None
            
            cleaned_text = self.text_processor.clean_text(text)
            
            skills = self.skills_extractor.extract_skills(cleaned_text)
            experience_years = self.skills_extractor.extract_experience_years(cleaned_text)
            
            emails = self.text_processor.extract_emails(cleaned_text)
            phones = self.text_processor.extract_phones(cleaned_text)
            entities = self.text_processor.extract_entities(cleaned_text)
            
            contact_info = {
                'emails': emails,
                'phones': phones
            }
            
            resume = Resume(
                text=cleaned_text,
                skills=skills,
                experience_years=experience_years,
                contact_info=contact_info,
                metadata=self.pdf_parser.extract_metadata(pdf_path)
            )
            
            logger.info(f"Analysis completed. Found {len(skills)} skills, {experience_years} years experience")
            
            if job_description:
                return self._analyze_job_match(resume, job_description)
            else:
                return AnalysisResult(
                    resume=resume,
                    job_match_score=0.0,
                    skills_match={},
                    missing_skills=[],
                    recommendations=[],
                    overall_rating="Not evaluated"
                )
        
        except Exception as e:
            logger.error(f"Error analyzing resume {pdf_path}: {str(e)}")
            return None
    
    def _analyze_job_match(self, resume: Resume, job_description: JobDescription) -> AnalysisResult:
        skills_match = {}
        missing_skills = []
        
        for required_skill in job_description.required_skills:
            is_present = any(skill.lower() == required_skill.lower() for skill in resume.skills)
            skills_match[required_skill] = is_present
            if not is_present:
                missing_skills.append(required_skill)
        
        match_score = len([v for v in skills_match.values() if v]) / len(skills_match) if skills_match else 0
        
        experience_match = resume.experience_years >= job_description.experience_required
        if experience_match:
            match_score += 0.1
        
        match_score = min(match_score, 1.0)
        
        recommendations = []
        if missing_skills:
            recommendations.append(f"Consider adding these skills: {', '.join(missing_skills[:3])}")
        if not experience_match:
            recommendations.append(f"Highlight experience (required: {job_description.experience_required} years)")
        
        if match_score >= 0.8:
            rating = "Excellent"
        elif match_score >= 0.6:
            rating = "Good"
        elif match_score >= 0.4:
            rating = "Average"
        else:
            rating = "Poor"
        
        return AnalysisResult(
            resume=resume,
            job_match_score=match_score,
            skills_match=skills_match,
            missing_skills=missing_skills,
            recommendations=recommendations,
            overall_rating=rating
        )