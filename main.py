import httpx
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from app.config import settings

app = FastAPI(title=settings.app_name, version="1.0.0")
origins = [x.strip() for x in settings.cors_origins.split(",") if x.strip()]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=False, allow_methods=["GET", "POST"], allow_headers=["Content-Type", "Authorization"])

class ChatRequest(BaseModel):
    message: str = Field(min_length=1, max_length=12000)
    conversation_id: str | None = None

class ChatResponse(BaseModel):
    status: str
    reply: str
    conversation_id: str | None = None

@app.get("/health")
async def health():
    return {"status": "ok", "service": settings.app_name, "environment": settings.app_env}

@app.get("/api/v1/status")
async def status():
    configured = bool(settings.llm_api_key and settings.llm_model and settings.llm_base_url)
    return {"api": "online", "ai_provider": "configured" if configured else "not_configured", "voice_provider": "not_configured", "database": "not_connected", "automation": "disabled"}

@app.post("/api/v1/chat", response_model=ChatResponse)
async def chat(payload: ChatRequest):
    if not settings.llm_api_key:
        raise HTTPException(status_code=503, detail="AI is not configured. Add LLM_API_KEY in the backend deployment variables.")
    base = settings.llm_base_url.rstrip("/")
    if not base.endswith("/v1"):
        base += "/v1"
    body = {"model": settings.llm_model, "messages": [
        {"role": "system", "content": "You are JARVIS, a helpful, concise personal AI assistant. Be honest about capabilities and never claim to have performed actions you did not perform."},
        {"role": "user", "content": payload.message}
    ], "temperature": 0.7}
    try:
        async with httpx.AsyncClient(timeout=settings.request_timeout_seconds) as client:
            response = await client.post(base + "/chat/completions", headers={"Authorization": f"Bearer {settings.llm_api_key}", "Content-Type": "application/json"}, json=body)
            response.raise_for_status()
            data = response.json()
            reply = data["choices"][0]["message"]["content"]
            if not isinstance(reply, str) or not reply.strip():
                raise ValueError("Empty model response")
            return ChatResponse(status="ok", reply=reply.strip(), conversation_id=payload.conversation_id)
    except httpx.HTTPStatusError as exc:
        raise HTTPException(status_code=502, detail=f"AI provider returned HTTP {exc.response.status_code}.") from exc
    except (httpx.HTTPError, KeyError, IndexError, TypeError, ValueError) as exc:
        raise HTTPException(status_code=502, detail="Could not get a valid response from the AI provider. Check backend logs and provider settings.") from exc
