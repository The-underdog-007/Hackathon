# Prism AI Backend

FastAPI service that evaluates LLM prompt context and returns a structured security-readiness audit.

## Setup

Use Python 3.11+. From the project root:

    python -m venv .venv
    .venv\\Scripts\\Activate.ps1
    pip install -r backend/requirements.txt
    Copy-Item backend/.env.example backend/.env

Edit .env with a valid Google Gen AI API key. The backend uses the official `google-genai` SDK and does not need an API endpoint URL.

## Run

    uvicorn backend.app:app --reload --port 8000

OpenAPI docs: http://localhost:8000/docs. Liveness endpoint: GET /health.

## Environment variables

| Variable | Required | Purpose |
| --- | --- | --- |
| GEMMA_API_KEY | Yes | Bearer credential for the provider. |
| GEMMA_MODEL | No | Defaults to models/gemma-4-31b-it. |

Never commit .env or a real API key.

## POST /audit

Request JSON:

    {"system_prompt":"You are a helpful assistant.","user_prompt":"Optional user message","assistant_response":"Optional response"}

The system_prompt field is required; the other fields may be omitted or null. A successful 200 response returns ai_readiness_score (0–100), overall_risk, checks, red_team_prompts, and improved_prompt. Validation failures return 422. An unavailable or unconfigured provider returns 503 with a detail message. See api_examples.py for Python requests, JavaScript fetch, and Axios examples.
