#!/usr/bin/env python3

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'src'))

from resume_analyzer.ml.relevance_model import RelevanceModel
from resume_analyzer.config import config


def main():
    print("Training relevance model...")
    
    model = RelevanceModel(model_type='logistic')
    
    resume_texts, job_texts, resume_skills, job_skills, labels = model.generate_training_data()
    
    results = model.train(resume_texts, job_texts, resume_skills, job_skills, labels)
    
    print(f"Training completed!")
    print(f"Accuracy: {results['accuracy']:.3f}")
    print(f"Features used: {results['feature_count']}")
    
    model.save_model(str(config.ML_MODEL_PATH))
    print(f"Model saved to: {config.ML_MODEL_PATH}")


if __name__ == "__main__":
    main()