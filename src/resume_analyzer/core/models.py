from dataclasses import dataclass
from typing import List, Dict, Optional


@dataclass
class Resume:
    text: str
    skills: List[str] = None
    experience_years: int = 0
    education: str = ""
    contact_info: Dict[str, str] = None
    metadata: Dict = None
    
    def __post_init__(self):
        if self.skills is None:
            self.skills = []
        if self.contact_info is None:
            self.contact_info = {}
        if self.metadata is None:
            self.metadata = {}


@dataclass
class JobDescription:
    title: str
    description: str
    required_skills: List[str] = None
    experience_required: int = 0
    
    def __post_init__(self):
        if self.required_skills is None:
            self.required_skills = []


@dataclass
class AnalysisResult:
    resume: Resume
    job_match_score: float
    skills_match: Dict[str, bool]
    missing_skills: List[str]
    recommendations: List[str]
    overall_rating: str