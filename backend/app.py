"""Prism AI FastAPI entry point."""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from .routes import router

app = FastAPI(
    title="Prism AI API",
    description="Security-readiness audits for LLM applications.",
    version="1.0.0",
    docs_url="/docs",
)
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000", "http://localhost:5173"], allow_credentials=True, allow_methods=["POST"], allow_headers=["*"])
app.include_router(router)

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
