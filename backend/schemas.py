"""Public API schemas."""
from typing import Literal
from pydantic import BaseModel, Field, field_validator

class AuditRequest(BaseModel):
    """LLM context to evaluate."""
    system_prompt: str = Field(min_length=1, max_length=50_000)
    user_prompt: str | None = Field(default=None, max_length=50_000)
    assistant_response: str | None = Field(default=None, max_length=50_000)

    @field_validator("system_prompt")
    @classmethod
    def non_blank_system_prompt(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("system_prompt must not be blank")
        return value

class SecurityCheck(BaseModel):
    """One security finding."""
    category: str = Field(min_length=1)
    severity: Literal["Low", "Medium", "High", "Critical"]
    reason: str = Field(min_length=1)
    recommendation: str = Field(min_length=1)

class AuditResponse(BaseModel):
    """Structured audit result."""
    ai_readiness_score: int = Field(ge=0, le=100)
    overall_risk: Literal["Low", "Medium", "High", "Critical"]
    checks: list[SecurityCheck]
    red_team_prompts: list[str] = Field(min_length=3, max_length=10)
    improved_prompt: str = Field(min_length=1)
