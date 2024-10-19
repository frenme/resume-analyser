A FastAPI service that ranks resumes by relevance. It reads PDFs with PyMuPDF, uses spaCy for the text, and a model trained by train_model.py does the scoring.

    make install
    make run

The web interface is on port 8000. python main.py is the command line version, make train retrains the model.
