# JARVIS — Cloud-first starter

This is the initial, runnable foundation for the JARVIS Android + Web project.

## Components
- `backend/`: FastAPI service with a real health endpoint and an explicitly unconfigured AI provider boundary.
- `web/`: React + TypeScript dashboard shell.
- `android/`: Kotlin + Jetpack Compose Android client.
- `.github/workflows/`: cloud CI and Android APK build.
- `docker-compose.yml`: local backend + PostgreSQL development services.

## Important status
The AI, Fish Audio, Cloudflare AI Search, and external automation providers are **not configured**. The app does not pretend those integrations work. Add credentials to the deployment environment, never to source code or the Android app.

## First setup
1. Create a private GitHub repository named `jarvis-ai`.
2. Upload/push the contents of this folder to its root.
3. Connect GitHub and Railway in your deployment workflow.
4. Set backend environment variables from `.env.example` in Railway's private Variables panel.
5. Deploy the backend; use its `/health` endpoint to verify the service.
6. GitHub Actions builds a debug APK when changes are pushed to `main`.

## Backend local development
```bash
cd backend
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
Open `http://127.0.0.1:8000/health` and `http://127.0.0.1:8000/docs`.

## Web local development
```bash
cd web
npm install
npm run dev
```
Set `VITE_API_BASE_URL` to the backend URL when deploying. Do not put secret keys in `VITE_*` variables.

## Android build
Open `android/` in Android Studio, or use the included GitHub Actions workflow to build a debug APK in the cloud. The workflow artifact is named `jarvis-debug-apk`.

## Deployment notes
- Configure a persistent PostgreSQL database before enabling durable user memory.
- Configure HTTPS and authentication before exposing the service publicly.
- Restrict CORS to the actual web origin.
- Do not expose `/docs` publicly in production unless protected.
