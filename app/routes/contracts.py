import os
from pathlib import Path
from fastapi import APIRouter, UploadFile, File, HTTPException
from config import ALLOWED_EXTENSIONS, MAX_FILE_SIZE_MB, GEMINI_API_KEY
from service.document_parser import extract_text
from service.gemini_analyse import analyze_contract
from models import AnalysisResult

router = APIRouter(
    prefix="/contracts",
    tags=["contracts"]
)

SAMPLE_PATH = Path(__file__).resolve().parents[2] / "samples" / "sample_nda.txt"

@router.post("/analyze", response_model=AnalysisResult)
async def analyze_uploaded_contract(
    file: UploadFile = File(...),
):
    """Upload a PDF or TXT contract for instant in-memory AI analysis"""

    if not GEMINI_API_KEY:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is not configured.")

    ext = os.path.splitext(file.filename or "")[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Only .pdf and .txt files are allowed.")

    content = await file.read()
    size_mb = len(content) / (1024 * 1024)

    if size_mb > MAX_FILE_SIZE_MB:
        raise HTTPException(status_code=400, detail=f"File exceeds {MAX_FILE_SIZE_MB} MB limit.")

    parsed = extract_text(content, file.filename)

    if not parsed["text"]:
        raise HTTPException(
            status_code=400,
            detail="No readable text found. Scanned image PDFs are not supported."
        )

    try:
        return await analyze_contract(parsed, file.filename)
    except Exception as e:
         raise HTTPException(status_code=502, detail=f"AI analysis failed: {str(e)}")

@router.get("/sample", response_model=AnalysisResult)
async def analyze_sample_contract():
    """Run instant analysis on the built-in sample NDA"""
    if not GEMINI_API_KEY:
        raise HTTPException(status_code=500, detail="GEMINI_API_KEY is not configured.")
    if not SAMPLE_PATH.exists():
        raise HTTPException(status_code=404, detail="Sample contract not found.")

    try:
        content = SAMPLE_PATH.read_bytes()
        parsed = extract_text(content, SAMPLE_PATH.name)
        return await analyze_contract(parsed, SAMPLE_PATH.name)
    except Exception as e:
        raise HTTPException(status_code=502, detail=f"AI analysis failed: {str(e)}")