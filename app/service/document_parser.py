import io
import os
from PyPDF2 import PdfReader

def extract_text(content: bytes, filename: str) -> dict:
    ext = os.path.splitext(filename)[1].lower()

    if ext == ".txt":
        text = content.decode("utf-8", errors="replace").strip()
        page_count = 1
    elif ext == ".pdf":
        reader = PdfReader(io.BytesIO(content))
        pages = [(page.extract_text() or "") for page in reader.pages]
        text ="\n".join(pages).strip()
        page_count = len(reader.pages)
    else:
        raise ValueError("Unsupported file type. Only PDF and TXT files are allowed.")

    return {
        "text": text, 
        "page_count": page_count,
        "word_count": len(text.split())
    }
    
