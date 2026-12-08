# AdvocAI — AI-Powered Contract Review & Risk Analyzer

**AdvocAI** is a full-stack, zero-retention legal intelligence web application that analyzes `.pdf` and `.txt` contracts in real time. Powered by **FastAPI** and **Google Gemini 3.6 Flash**, it extracts key clauses, flags one-sided or high-risk terms (tailored for Indian contract law), and generates plain-English negotiation checklists in seconds.

🔗 **Live App:** [advocai-webui-lsmz.vercel.app](https://advocai-webui-lsmz.vercel.app)  
⚙️ **Live API & Swagger Docs:** [https://onrender.com](https://onrender.com)

> **Note:** The backend runs on Render's free tier and spins down after 15 minutes of inactivity. If the first request takes ~30–50 seconds, the server is simply waking up—subsequent analyses complete in seconds.

---

## ✨ Key Features

- **Zero-Retention, In-Memory Architecture:** Uploaded contracts are parsed directly in RAM (`io.BytesIO`) and never written to disk or stored in a database—eliminating data-leak risks and storage overhead.
- **Deterministic Structured AI Outputs:** Uses `google-genai` with strict **Pydantic** response schemas to guarantee reliable, type-safe JSON analysis every time.
- **Automated Risk Scoring & Triage:** Categorizes contract risks into `low`, `medium`, `high`, and `critical` severity levels with actionable negotiation recommendations.
- **Plain-English Clause Breakdown:** Distinguishes standard vs. non-standard clauses and translates complex legalese into clear explanations alongside the original contract text.
- **One-Click Sample NDA:** Built-in sample contract endpoint (`GET /contracts/sample`) so visitors can test the full analysis pipeline immediately without needing a PDF on hand.

---

## 🛠️ Tech Stack

### Backend
- **Framework:** Python 3.13, FastAPI, Uvicorn
- **AI & Validation:** Google GenAI SDK (`gemini-3.6-flash`), Pydantic v2
- **Document Parsing:** PyPDF2 (in-memory stream parsing)

### Frontend
- **Framework:** Next.js (App Router), React, TypeScript
- **Styling:** Tailwind CSS, shadcn/ui (Dark obsidian & slate theme)

---

## 🏗️ Architecture Overview

```text
User Upload (.pdf / .txt)
        │
        ▼
┌───────────────────┐
│  Next.js Frontend │  ──► Drag-and-drop UI / Sample NDA trigger
└─────────┬─────────┘
          │ Multipart Form / REST API
          ▼
┌───────────────────┐
│  FastAPI Backend  │  ──► Validates size/type & extracts text in RAM
└─────────┬─────────┘
          │ Structured Schema Prompt
          ▼
┌───────────────────┐
│ Gemini 3.6 Flash  │  ──► Returns validated Pydantic JSON (Clauses, Risks, Summary)
└───────────────────┘
```

---

## 📂 Project Structure

```text
07-AdvocAI/
├── app/
│   ├── config.py                  # App settings & environment variables
│   ├── main.py                    # FastAPI app initialization & CORS setup
│   ├── models.py                  # Pydantic schemas for structured AI outputs
│   ├── routes/
│   │   └── contracts.py           # /contracts/analyze and /contracts/sample endpoints
│   └── service/
│       ├── document_parser.py     # In-memory PDF & TXT text extraction
│       ├── gemini_analyse.py      # Async Gemini 3.6 Flash integration
│       └── prompt.py              # Legal analysis system prompt
├── samples/
│   └── sample_nda.txt             # Pre-loaded sample NDA for instant testing
├── pyproject.toml                 # Project dependencies
└── README.md
```

---

## 🚀 Local Setup & Installation

### 1. Clone the Repository
```bash
git clone https://github.com<your-username>/07-AdvocAI.git
cd 07-AdvocAI
```

### 2. Backend Setup (FastAPI)
```bash
# Create and activate virtual environment
python -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install fastapi uvicorn python-multipart pypdf2 google-genai python-dotenv pydantic

# Set up environment variables
echo "GEMINI_API_KEY=your_google_gemini_api_key" > .env

# Run the API server
cd app
uvicorn main:app --reload
```
The API will be available at `http://localhost:8000` (interactive docs at `http://localhost:8000/docs`).

### 3. Frontend Setup (Next.js)
```bash
cd <your-frontend-folder>
npm install

# Point to local FastAPI server
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

npm run dev
```
Open `http://localhost:3000` in your browser.

---

## 📡 API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Health check and available endpoint directory |
| `POST` | `/contracts/analyze` | Accepts a `.pdf` or `.txt` file (`multipart/form-data`) and returns full AI risk & clause analysis |
| `GET` | `/contracts/sample` | Runs live AI analysis on the built-in `samples/sample_nda.txt` contract |

---

## ⚠️ Disclaimer
*AdvocAI provides AI-generated contract insights for informational and educational purposes only and does not constitute formal legal advice.*