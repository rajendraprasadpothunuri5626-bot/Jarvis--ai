# Architecture decisions

- Android client: Kotlin + Jetpack Compose; communicates with backend over HTTPS.
- Backend: FastAPI, deployed as a Railway service using Docker.
- AI: provider adapter uses an OpenAI-compatible chat-completions contract. Provider-specific adapters can be added without changing API routes.
- Persistence: PostgreSQL is planned; database migrations and repository layer are the next implementation increment.
- Voice: Fish Audio integration is pending credentials and endpoint selection.
- Research: Cloudflare AI Search is an optional retrieval integration, not a general web search substitute.
- Security: credentials are server-side environment variables. Never put provider keys in Android resources or Git.
