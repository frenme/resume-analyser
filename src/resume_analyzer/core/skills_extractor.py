import re
from typing import List, Set
from .text_processor import TextProcessor


class SkillsExtractor:
    def __init__(self):
        self.text_processor = TextProcessor()
        self.tech_skills = {
            'python', 'java', 'javascript', 'typescript', 'c++', 'c#', 'php', 'ruby',
            'go', 'rust', 'swift', 'kotlin', 'scala', 'r', 'matlab', 'sql', 'nosql',
            'html', 'css', 'react', 'angular', 'vue', 'nodejs', 'express', 'django',
            'flask', 'spring', 'laravel', 'rails', 'asp.net', 'tensorflow', 'pytorch',
            'keras', 'scikit-learn', 'pandas', 'numpy', 'matplotlib', 'docker',
            'kubernetes', 'jenkins', 'git', 'github', 'gitlab', 'aws', 'azure',
            'gcp', 'linux', 'windows', 'macos', 'mysql', 'postgresql', 'mongodb',
            'redis', 'elasticsearch', 'spark', 'hadoop', 'kafka', 'rabbitmq',
            'microservices', 'restapi', 'graphql', 'oauth', 'jwt', 'ci/cd', 'devops',
            'agile', 'scrum', 'kanban', 'jira', 'confluence', 'slack', 'teams',
            'fastapi', 'pytest', 'nginx', 'apache', 'terraform', 'ansible'
        }
        
        self.soft_skills = {
            'leadership', 'communication', 'teamwork', 'problem-solving',
            'analytical', 'creative', 'adaptable', 'flexible', 'organized',
            'detail-oriented', 'time-management', 'multitasking', 'collaboration',
            'critical-thinking', 'decision-making', 'presentation', 'negotiation',
            'mentoring', 'coaching', 'project-management'
        }
    
    def extract_skills(self, text: str) -> List[str]:
        text_lower = text.lower()
        found_skills = set()
        
        all_skills = self.tech_skills.union(self.soft_skills)
        
        for skill in all_skills:
            if self._find_skill_in_text(skill, text_lower):
                found_skills.add(skill)
        
        return list(found_skills)
    
    def _find_skill_in_text(self, skill: str, text: str) -> bool:
        patterns = [
            rf'\b{re.escape(skill)}\b',
            rf'\b{re.escape(skill.replace("-", ""))}\b',
            rf'\b{re.escape(skill.replace(".", ""))}\b'
        ]
        
        for pattern in patterns:
            if re.search(pattern, text, re.IGNORECASE):
                return True
        return False
    
    def categorize_skills(self, skills: List[str]) -> dict:
        tech = [skill for skill in skills if skill in self.tech_skills]
        soft = [skill for skill in skills if skill in self.soft_skills]
        
        return {
            'technical': tech,
            'soft': soft
        }
    
    def extract_experience_years(self, text: str) -> int:
        patterns = [
            r'(\d+)\+?\s*years?\s*(?:of\s*)?experience',
            r'(\d+)\+?\s*years?\s*in',
            r'experience\s*(?:of\s*)?(\d+)\+?\s*years?'
        ]
        
        years = []
        for pattern in patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            years.extend([int(match) for match in matches])
        
        return max(years) if years else 0