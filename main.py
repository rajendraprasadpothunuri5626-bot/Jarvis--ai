from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from app.config import settings

app = FastAPI(title=settings.app_name, version="0.1.0")

origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["Authorization", "Content-Type"],
)

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    conversation_id: str | None = None

class ChatResponse(BaseModel):
    status: str
    reply: str
    conversation_id: str | None = None

@app.get("/health")
async def health():
    # This reports this process only; it does not imply external providers are connected.
    return {"status": "ok", "service": settings.app_name, "environment": settings.app_env}

@app.get("/api/v1/status")
async def status():
    return {
        "api": "online",
        "ai_provider": "configured" if settings.llm_provider != "none" and settings.llm_api_key else "not_configured",
        "voice_provider": "not_configured",
        "database": "not_connected",
        "automation": "disabled",
    }

@app.post("/api/v1/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest):
    if settings.llm_provider == "none" or not settings.llm_api_key:
        raise HTTPException(
            status_code=503,
            detail="AI provider is not configured. Add provider settings to the backend environment.",
        )
    # Provider adapters will be implemented in the next phase. Do not return a fake AI answer.
    raise HTTPException(status_code=501, detail="Configured provider adapter is not implemented yet.")
