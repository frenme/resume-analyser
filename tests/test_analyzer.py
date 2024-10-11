import unittest
import tempfile
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / 'src'))

from resume_analyzer.core.analyzer import ResumeAnalyzer
from resume_analyzer.core.models import JobDescription


class TestResumeAnalyzer(unittest.TestCase):
    
    def setUp(self):
        self.analyzer = ResumeAnalyzer()
    
    def test_skills_extractor(self):
        text = "I have 5 years of experience in Python, JavaScript, and React development."
        skills = self.analyzer.skills_extractor.extract_skills(text)
        
        self.assertIn('python', skills)
        self.assertIn('javascript', skills)
        self.assertIn('react', skills)
    
    def test_experience_extraction(self):
        text = "Software engineer with 5 years of experience in web development."
        years = self.analyzer.skills_extractor.extract_experience_years(text)
        
        self.assertEqual(years, 5)
    
    def test_text_cleaning(self):
        dirty_text = "   Hello    World!   \n\n  Test   "
        cleaned = self.analyzer.text_processor.clean_text(dirty_text)
        
        self.assertEqual(cleaned, "Hello World! Test")
    
    def test_job_matching(self):
        resume_text = "Python developer with Django experience"
        job_desc = JobDescription(
            title="Python Developer",
            description="We need a Python developer",
            required_skills=["python", "django"],
            experience_required=2
        )
        
        self.analyzer.text_processor.nlp = None
        
        skills = self.analyzer.skills_extractor.extract_skills(resume_text)
        
        self.assertIn('python', skills)
        self.assertIn('django', skills)


if __name__ == '__main__':
    unittest.main()