"""Prism AI FastAPI entry point."""
import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .config import get_settings
from .routes import router

logger = logging.getLogger(__name__)

app = FastAPI(
    title="Prism AI API",
    description="Security-readiness audits for LLM applications.",
    version="1.0.0",
    docs_url="/docs",
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://127.0.0.1:3000", "http://localhost:5173", "http://127.0.0.1:5173", "http://localhost:5500", "http://127.0.0.1:5500"],
    allow_credentials=True,
    allow_methods=["GET", "POST"],
    allow_headers=["*"],
)
app.include_router(router)

@app.on_event("startup")
async def log_gemma_configuration() -> None:
    """Log key availability without exposing the credential itself."""
    api_key = get_settings().gemma_api_key
    is_configured = bool(api_key and not api_key.startswith("YOUR_"))
    logger.info("Gemma API key loaded: %s", "yes" if is_configured else "no")

@app.get("/", tags=["Health"])
async def root() -> dict[str, str]:
    """Provide a simple response that confirms the API is reachable."""
    return {
        "status": "running",
        "message": "MediGuide AI Backend is running",
    }

@app.get("/health", tags=["Health"])
async def health_check() -> dict[str, str]:
    """Provide a liveness response for health checks."""
    return {"status": "healthy"}
