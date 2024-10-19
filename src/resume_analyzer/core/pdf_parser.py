import fitz
from typing import Optional


class PDFParser:
    def __init__(self):
        pass
    
    def extract_text(self, pdf_path: str) -> Optional[str]:
        try:
            doc = fitz.open(pdf_path)
            text = ""
            
            for page_num in range(len(doc)):
                page = doc[page_num]
                text += page.get_text() + "\n"
            
            doc.close()
            return text.strip()
        except Exception as e:
            print(f"Error parsing PDF: {e}")
            return None
    
    def extract_metadata(self, pdf_path: str) -> dict:
        try:
            doc = fitz.open(pdf_path)
            metadata = doc.metadata
            doc.close()
            return metadata
        except Exception as e:
            print(f"Error extracting metadata: {e}")
            return {}