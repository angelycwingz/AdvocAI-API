from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from routes.contracts import router as contracts_router


app = FastAPI(
    title="AdvocAI API",
    description="Zero-retention AI Contract Review & Risk Analyzer powered by Gemini",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["https://advocai-webui-lsmz.vercel.app", "http://localhost:3000"],  # Restrict to your frontend domain once deployed
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/")
async def root():
    return {
        "app": "AdvocAI API",
        "version": "1.0.0",
        "endpoint": {
            "POST /contracts/analyze": "Upload a PDF or TXT contract for instant analysis",
            "GET /contracts/sample": "Analyze the built-in sample NDA",
            "GET /docs": "Interactive Swagger API documentation"
        }
    }

app.include_router(contracts_router)
