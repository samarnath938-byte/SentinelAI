from fastapi import FastAPI, HTTPException
from fastapi import Request
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, HttpUrl
from pathlib import Path
from detector import detect_phishing
app = FastAPI(
    title="SentinelAI",
    description="AI-powered Phishing URL Detection System",
    version="1.0"
)
BASE_DIR = Path(__file__).resolve().parent.parent
FRONTEND_DIR = BASE_DIR / "frontend"
app.mount(
"/static",
StaticFiles(directory=FRONTEND_DIR),
    name="static"
)
class URLInput(BaseModel):
    url: str
    @app.get("/")
    def home():
     return FileResponse(FRONTEND_DIR / "index.html")
@app.post("/scan")
def scan_url(data: URLInput):
    try:
       result = detect_phishing(str(data.url))
       return result
    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=str(error)
)