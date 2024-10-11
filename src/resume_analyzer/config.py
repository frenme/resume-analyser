import os
from pathlib import Path


class Config:
    PROJECT_ROOT = Path(__file__).parent.parent.parent
    UPLOAD_DIR = PROJECT_ROOT / "uploads"
    MODELS_DIR = PROJECT_ROOT / "models"
    
    MAX_FILE_SIZE = 10 * 1024 * 1024
    ALLOWED_EXTENSIONS = ['.pdf']
    
    SPACY_MODEL = "en_core_web_sm"
    
    ML_MODEL_PATH = MODELS_DIR / "relevance_model.pkl"
    
    def __init__(self):
        self.UPLOAD_DIR.mkdir(exist_ok=True)
        self.MODELS_DIR.mkdir(exist_ok=True)


config = Config()