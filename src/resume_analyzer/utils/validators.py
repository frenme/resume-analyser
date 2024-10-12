import os
from pathlib import Path
from typing import Tuple, Optional
from ..config import config


def validate_pdf_file(file_path: str) -> Tuple[bool, Optional[str]]:
    if not os.path.exists(file_path):
        return False, "File does not exist"
    
    file_size = os.path.getsize(file_path)
    if file_size > config.MAX_FILE_SIZE:
        return False, f"File too large. Max size: {config.MAX_FILE_SIZE / (1024*1024):.1f}MB"
    
    if file_size == 0:
        return False, "File is empty"
    
    file_ext = Path(file_path).suffix.lower()
    if file_ext not in config.ALLOWED_EXTENSIONS:
        return False, f"Invalid file extension. Allowed: {config.ALLOWED_EXTENSIONS}"
    
    try:
        with open(file_path, 'rb') as f:
            header = f.read(4)
            if header != b'%PDF':
                return False, "Invalid PDF file format"
    except Exception as e:
        return False, f"Error reading file: {str(e)}"
    
    return True, None


def validate_job_description(job_desc: dict) -> Tuple[bool, Optional[str]]:
    if not isinstance(job_desc, dict):
        return False, "Job description must be a dictionary"
    
    required_fields = ['title', 'description']
    for field in required_fields:
        if field not in job_desc or not job_desc[field].strip():
            return False, f"Field '{field}' is required and cannot be empty"
    
    if 'required_skills' in job_desc and not isinstance(job_desc['required_skills'], list):
        return False, "required_skills must be a list"
    
    if 'experience_required' in job_desc:
        try:
            exp = int(job_desc['experience_required'])
            if exp < 0 or exp > 50:
                return False, "experience_required must be between 0 and 50"
        except (ValueError, TypeError):
            return False, "experience_required must be a valid integer"
    
    return True, None