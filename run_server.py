#!/usr/bin/env python3

import sys
import uvicorn
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent / 'src'))

if __name__ == "__main__":
    uvicorn.run(
        "resume_analyzer.web.app:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )