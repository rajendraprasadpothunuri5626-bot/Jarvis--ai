# JARVIS — Cloud-first MVP

A practical starter for an Android client, React web console, and FastAPI cloud backend. This is an MVP foundation, not a finished autonomous assistant.

## Included and working
- FastAPI health and integration-status endpoints.
- OpenAI-compatible chat endpoint (set provider key/model/base URL on the server).
- React web console sends chat requests to the backend.
- Android Compose chat client sends requests to the backend after you set its HTTPS URL.
- Docker Compose PostgreSQL development service and GitHub Actions workflows.

## Not implemented yet
Fish Audio speech, Cloudflare AI Search, persistent conversation memory, user authentication, database migrations/storage, tool execution, device automation, push notifications, and production monitoring. These are not represented as working.

## Deploy backend to Railway
1. Push this repository to a **private** GitHub repository.
2. Create a Railway project from that GitHub repository. Set the service root/build configuration to use `backend/Dockerfile` (or use the root `railway.json`).
3. Add variables: `LLM_API_KEY`, `LLM_BASE_URL` (default `https://api.openai.com/v1`), `LLM_MODEL` (default `gpt-4o-mini`), and `CORS_ORIGINS` (your deployed web origin).
4. Deploy and check `https://YOUR-DOMAIN/health`.
5. Never put API keys in GitHub, the Android app, or `VITE_*` variables.

## Web console
Set `VITE_API_BASE_URL` to your HTTPS Railway backend URL, then run `cd web && npm install && npm run build`.

## Android
Replace `https://YOUR-RAILWAY-DOMAIN.up.railway.app` in `android/app/build.gradle.kts` with your real HTTPS backend URL. Open `android/` in Android Studio and build the app. The GitHub Actions workflow can also build a debug APK.

## Local backend
```bash
cd backend
python -m venv .venv
# activate the environment, then:
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Security before public launch
Add authentication, per-user authorization, rate limiting, request logging with secret redaction, a real database layer, backups, and strict CORS. Do not expose an unauthenticated chat endpoint publicly for production use.
