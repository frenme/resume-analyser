import numpy as np
import pickle
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report
from typing import List, Tuple, Optional
from .feature_extractor import FeatureExtractor


class RelevanceModel:
    def __init__(self, model_type='logistic'):
        self.feature_extractor = FeatureExtractor()
        
        if model_type == 'logistic':
            self.model = LogisticRegression(random_state=42)
        elif model_type == 'random_forest':
            self.model = RandomForestClassifier(n_estimators=100, random_state=42)
        else:
            raise ValueError("model_type must be 'logistic' or 'random_forest'")
        
        self.is_trained = False
    
    def prepare_features(self, resume_texts: List[str], job_texts: List[str], 
                        resume_skills: List[List[str]], job_skills: List[List[str]]) -> np.ndarray:
        features_list = []
        
        for i, (resume_text, job_text) in enumerate(zip(resume_texts, job_texts)):
            basic_features = self.feature_extractor.extract_basic_features(resume_text, job_text)
            
            similarity = self.feature_extractor.calculate_text_similarity(resume_text, job_text)
            
            skills_features = self.feature_extractor.extract_skills_features(
                resume_skills[i], job_skills[i]
            )
            
            combined_features = np.concatenate([basic_features, [similarity], skills_features])
            features_list.append(combined_features)
        
        return np.array(features_list)
    
    def train(self, resume_texts: List[str], job_texts: List[str], 
              resume_skills: List[List[str]], job_skills: List[List[str]], 
              labels: List[int]) -> dict:
        
        X = self.prepare_features(resume_texts, job_texts, resume_skills, job_skills)
        y = np.array(labels)
        
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42, stratify=y
        )
        
        self.model.fit(X_train, y_train)
        self.is_trained = True
        
        y_pred = self.model.predict(X_test)
        accuracy = accuracy_score(y_test, y_pred)
        
        return {
            'accuracy': accuracy,
            'classification_report': classification_report(y_test, y_pred),
            'feature_count': X.shape[1]
        }
    
    def predict_relevance(self, resume_text: str, job_text: str, 
                         resume_skills: List[str], job_skills: List[str]) -> Tuple[int, float]:
        if not self.is_trained:
            raise ValueError("Model must be trained before prediction")
        
        features = self.prepare_features([resume_text], [job_text], [resume_skills], [job_skills])
        
        prediction = self.model.predict(features)[0]
        probability = self.model.predict_proba(features)[0]
        
        return prediction, max(probability)
    
    def save_model(self, filepath: str):
        if not self.is_trained:
            raise ValueError("Cannot save untrained model")
        
        model_data = {
            'model': self.model,
            'feature_extractor': self.feature_extractor,
            'is_trained': self.is_trained
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
    
    def load_model(self, filepath: str):
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        
        self.model = model_data['model']
        self.feature_extractor = model_data['feature_extractor']
        self.is_trained = model_data['is_trained']
    
    def generate_training_data(self) -> Tuple[List[str], List[str], List[List[str]], List[List[str]], List[int]]:
        resume_texts = [
            "Software Engineer with 5 years of experience in Python, Django, and React. Strong background in web development and machine learning.",
            "Data Scientist with expertise in Python, R, SQL, and machine learning. Experience with TensorFlow and scikit-learn.",
            "Frontend Developer specializing in React, JavaScript, and CSS. 3 years of experience building responsive web applications.",
            "Marketing Manager with 7 years of experience in digital marketing, SEO, and social media management.",
            "DevOps Engineer with experience in Docker, Kubernetes, AWS, and CI/CD pipelines. Strong Linux administration skills."
        ]
        
        job_texts = [
            "Looking for a Senior Python Developer with Django experience for web application development.",
            "Data Scientist position requiring Python, machine learning, and statistical analysis skills.",
            "Frontend Developer needed with React and JavaScript expertise for e-commerce platform.",
            "Software Engineer position for backend development using Python and microservices.",
            "DevOps Engineer role requiring Docker, Kubernetes, and cloud platform experience."
        ]
        
        resume_skills = [
            ["python", "django", "react", "javascript", "machine-learning"],
            ["python", "r", "sql", "tensorflow", "scikit-learn", "machine-learning"],
            ["react", "javascript", "css", "html", "responsive-design"],
            ["marketing", "seo", "social-media", "digital-marketing"],
            ["docker", "kubernetes", "aws", "linux", "ci/cd", "devops"]
        ]
        
        job_skills = [
            ["python", "django", "web-development"],
            ["python", "machine-learning", "statistics"],
            ["react", "javascript", "frontend"],
            ["python", "microservices", "backend"],
            ["docker", "kubernetes", "cloud", "devops"]
        ]
        
        labels = [1, 1, 1, 0, 1]
        
        return resume_texts, job_texts, resume_skills, job_skills, labels