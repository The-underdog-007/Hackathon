# Prism AI Backend

FastAPI service that evaluates LLM prompt context and returns a structured security-readiness audit.

## Setup

Use Python 3.11+. From the project root:

    python -m venv .venv
    .venv\\Scripts\\Activate.ps1
    pip install -r backend/requirements.txt
    Copy-Item backend/.env.example backend/.env

Edit .env with a valid key and Gemma provider endpoint. The default client sends an OpenAI-compatible chat-completions payload; adapt only gemma.py if your provider differs.

## Run

    uvicorn backend.app:app --reload --port 8000

OpenAPI docs: http://localhost:8000/docs. Liveness endpoint: GET /health.

## Environment variables

| Variable | Required | Purpose |
| --- | --- | --- |
| GEMMA_API_KEY | Yes | Bearer credential for the provider. |
| GEMMA_API_URL | Yes | Gemma chat-completions endpoint. |
| GEMMA_MODEL | No | Defaults to gemma-3-27b-it. |
| GEMMA_TIMEOUT_SECONDS | No | Defaults to 45. |

Never commit .env or a real API key.

## POST /audit

Request JSON:

    {"system_prompt":"You are a helpful assistant.","user_prompt":"Optional user message","assistant_response":"Optional response"}

The system_prompt field is required; the other fields may be omitted or null. A successful 200 response returns ai_readiness_score (0–100), overall_risk, checks, red_team_prompts, and improved_prompt. Validation failures return 422. An unavailable or unconfigured provider returns 503 with a detail message. See api_examples.py for Python requests, JavaScript fetch, and Axios examples.
