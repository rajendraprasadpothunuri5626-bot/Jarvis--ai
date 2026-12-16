import httpx
from app.config import settings

class ProviderNotConfigured(RuntimeError):
    pass

async def generate_reply(message: str) -> str:
    # OpenAI-compatible endpoint adapter. Configure a provider URL, key and model.
    if not all([settings.ai_base_url, settings.ai_api_key, settings.ai_model]):
        raise ProviderNotConfigured(
            "AI provider is not configured. Set AI_BASE_URL, AI_API_KEY and AI_MODEL."
        )
    url = settings.ai_base_url.rstrip("/") + "/chat/completions"
    headers = {"Authorization": f"Bearer {settings.ai_api_key}"}
    payload = {
        "model": settings.ai_model,
        "messages": [
            {"role": "system", "content": "You are JARVIS, a calm, professional personal assistant. Never claim an action succeeded unless a tool confirms it."},
            {"role": "user", "content": message},
        ],
        "temperature": 0.4,
    }
    async with httpx.AsyncClient(timeout=60) as client:
        response = await client.post(url, headers=headers, json=payload)
        response.raise_for_status()
        data = response.json()
    try:
        return data["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as exc:
        raise RuntimeError("AI provider returned an unexpected response format.") from exc
