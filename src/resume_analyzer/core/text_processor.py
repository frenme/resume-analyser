import spacy
import re
from typing import List, Dict
from .models import Resume


class TextProcessor:
    def __init__(self):
        try:
            self.nlp = spacy.load("en_core_web_sm")
            self.nlp.max_length = 2000000
        except OSError:
            print("spaCy model not found. Run: python -m spacy download en_core_web_sm")
            self.nlp = None
    
    def clean_text(self, text: str) -> str:
        text = re.sub(r'\s+', ' ', text)
        text = re.sub(r'[^\w\s.,;:()-]', '', text)
        return text.strip()
    
    def extract_entities(self, text: str) -> Dict[str, List[str]]:
        if not self.nlp:
            return {}
        
        doc = self.nlp(text)
        entities = {
            'PERSON': [],
            'ORG': [],
            'GPE': [],
            'DATE': []
        }
        
        for ent in doc.ents:
            if ent.label_ in entities:
                entities[ent.label_].append(ent.text)
        
        return entities
    
    def extract_emails(self, text: str) -> List[str]:
        email_pattern = r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b'
        return re.findall(email_pattern, text)
    
    def extract_phones(self, text: str) -> List[str]:
        phone_pattern = r'[\+]?[1-9]?[0-9]{7,15}'
        return re.findall(phone_pattern, text)
    
    def tokenize_and_lemmatize(self, text: str) -> List[str]:
        if not self.nlp:
            return text.lower().split()
        
        doc = self.nlp(text.lower())
        tokens = []
        
        for token in doc:
            if not token.is_stop and not token.is_punct and token.is_alpha:
                tokens.append(token.lemma_)
        
        return tokens