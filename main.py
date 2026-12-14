
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os

app = FastAPI(title="ALI AI Core")

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "https://3alola2050.github.io"
    ],
    allow_credentials=False,
    allow_methods=["GET", "POST"],
    allow_headers=["Content-Type"],
)

class ChatRequest(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "name": "ALI AI",
        "status": "online",
        "version": "0.1"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/chat")
def chat(request: ChatRequest):
    api_key = os.getenv("GEMINI_API_KEY")

    if not api_key:
        return {
            "reply": "ALI AI Core is running, but the AI model is not connected yet."
        }

    return {
        "reply": "ALI AI Core is ready for AI integration."
    }
