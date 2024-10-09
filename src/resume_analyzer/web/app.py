from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
from fastapi.responses import HTMLResponse
from pathlib import Path
import os

from .api import app as api_app


web_dir = Path(__file__).parent
templates = Jinja2Templates(directory=str(web_dir / "templates"))

app = FastAPI(
    title="Resume Analyzer Web App",
    description="AI-powered resume analysis with web interface",
    version="1.0.0"
)

app.mount("/static", StaticFiles(directory=str(web_dir / "static")), name="static")
app.mount("/api", api_app)

@app.get("/", response_class=HTMLResponse)
async def index(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/analyze", response_class=HTMLResponse)
async def analyze_page(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

app.include_router(api_app.router, prefix="")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)