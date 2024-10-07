import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from typing import List, Dict, Tuple
import re


class FeatureExtractor:
    def __init__(self):
        self.vectorizer = TfidfVectorizer(
            max_features=1000,
            stop_words='english',
            ngram_range=(1, 2),
            lowercase=True
        )
        self.is_fitted = False
    
    def extract_basic_features(self, resume_text: str, job_text: str) -> np.ndarray:
        features = []
        
        features.append(len(resume_text.split()))
        
        education_keywords = ['bachelor', 'master', 'phd', 'degree', 'university', 'college']
        education_count = sum(1 for keyword in education_keywords if keyword in resume_text.lower())
        features.append(education_count)
        
        certification_keywords = ['certified', 'certification', 'certificate']
        cert_count = sum(1 for keyword in certification_keywords if keyword in resume_text.lower())
        features.append(cert_count)
        
        experience_pattern = r'(\d+)\+?\s*years?'
        experience_matches = re.findall(experience_pattern, resume_text, re.IGNORECASE)
        max_experience = max([int(x) for x in experience_matches]) if experience_matches else 0
        features.append(max_experience)
        
        job_keywords = job_text.lower().split()
        keyword_overlap = len([word for word in resume_text.lower().split() if word in job_keywords])
        features.append(keyword_overlap)
        
        return np.array(features)
    
    def extract_tfidf_features(self, resume_texts: List[str], job_texts: List[str]) -> Tuple[np.ndarray, np.ndarray]:
        combined_texts = resume_texts + job_texts
        
        if not self.is_fitted:
            tfidf_matrix = self.vectorizer.fit_transform(combined_texts)
            self.is_fitted = True
        else:
            tfidf_matrix = self.vectorizer.transform(combined_texts)
        
        resume_vectors = tfidf_matrix[:len(resume_texts)]
        job_vectors = tfidf_matrix[len(resume_texts):]
        
        return resume_vectors.toarray(), job_vectors.toarray()
    
    def calculate_text_similarity(self, resume_text: str, job_text: str) -> float:
        if not self.is_fitted:
            texts = [resume_text, job_text]
            vectors = self.vectorizer.fit_transform(texts)
            self.is_fitted = True
        else:
            vectors = self.vectorizer.transform([resume_text, job_text])
        
        similarity = cosine_similarity(vectors[0:1], vectors[1:2])[0][0]
        return similarity
    
    def extract_skills_features(self, resume_skills: List[str], job_skills: List[str]) -> np.ndarray:
        features = []
        
        features.append(len(resume_skills))
        
        skill_matches = len(set(resume_skills) & set(job_skills))
        features.append(skill_matches)
        
        skill_match_ratio = skill_matches / len(job_skills) if job_skills else 0
        features.append(skill_match_ratio)
        
        unique_skills = len(set(resume_skills) - set(job_skills))
        features.append(unique_skills)
        
        return np.array(features)