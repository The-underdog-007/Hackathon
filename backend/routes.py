"""HTTP handlers."""
from fastapi import APIRouter, Depends, HTTPException, status
from .config import Settings, get_settings
from .gemma import GemmaConfigurationError, GemmaError, audit_with_gemma
from .schemas import AuditRequest, AuditResponse

router = APIRouter(tags=["Audit"])

@router.post("/audit", response_model=AuditResponse, summary="Audit an LLM application")
async def audit(request: AuditRequest, settings: Settings = Depends(get_settings)) -> AuditResponse:
    """Return a structured security assessment."""
    try: return await audit_with_gemma(request, settings)
    except GemmaConfigurationError as exc: raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(exc)) from exc
    except GemmaError as exc: raise HTTPException(status_code=status.HTTP_503_SERVICE_UNAVAILABLE, detail=str(exc)) from exc
