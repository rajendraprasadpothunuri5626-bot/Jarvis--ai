# JARVIS AI

Android-first personal AI assistant with a Railway-hosted FastAPI backend.

## Status
Initial backend foundation. AI provider credentials and PostgreSQL are not configured yet.
No integrations are reported operational until configured and tested.

## Backend quick start
1. Copy `.env.example` to `.env`.
2. Create a virtual environment and install `backend/requirements.txt`.
3. Run `uvicorn app.main:app --app-dir backend --reload`.
4. Open `/docs` for the API documentation.

## Railway
Deploy the repository root using `backend/Dockerfile` as the Dockerfile path.
Set `APP_ENV=production`, `CORS_ORIGINS` to your Android/web origins, and configure provider secrets in Railway Variables.
Add PostgreSQL separately when ready; set `DATABASE_URL` to its private connection URL.

## Security
Never commit `.env`, API keys, tokens, or user data. The initial chat endpoint reports a clear configuration error if no AI provider is configured; it does not fabricate AI responses.
