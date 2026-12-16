from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from app.config import settings
from app.schemas import ChatRequest, ChatResponse
from app.ai_engine.provider import generate_reply, ProviderNotConfigured

app = FastAPI(title=settings.app_name, version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "DELETE"],
    allow_headers=["Authorization", "Content-Type"],
)

@app.get("/")
async def root():
    return {"name": settings.app_name, "status": "online", "version": "0.1.0"}

@app.get(f"{settings.api_v1_prefix}/status")
async def status():
    return {
        "api": "online",
        "ai_provider_configured": bool(settings.ai_base_url and settings.ai_api_key and settings.ai_model),
        "database_configured": bool(settings.database_url),
        "voice_provider_configured": bool(settings.fish_audio_api_key),
        "environment": settings.app_env,
    }

@app.post(f"{settings.api_v1_prefix}/chat", response_model=ChatResponse)
async def chat(body: ChatRequest):
    try:
        reply = await generate_reply(body.message)
        return ChatResponse(status="completed", response=reply, conversation_id=body.conversation_id, provider=settings.ai_provider)
    except ProviderNotConfigured as exc:
        raise HTTPException(status_code=503, detail=str(exc))
    except Exception as exc:
        # Do not expose provider response bodies, credentials or internal stack traces.
        raise HTTPException(status_code=502, detail="AI provider request failed. Check server logs.") from exc
