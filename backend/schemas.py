from typing import Any

from pydantic import BaseModel, Field


class JobMatchRequest(BaseModel):
    goal: str = Field(..., min_length=2, description="Target role to search for.")
    location: str = Field(default="india", description="Job location filter.")
    limit: int = Field(default=5, ge=1, le=20, description="Maximum jobs to evaluate.")
    resume_path: str | None = Field(
        default=None,
        description="Optional local resume path. Falls back to the default resume file.",
    )


class JobEvaluation(BaseModel):
    job_title: str | None = None
    company: str | None = None
    apply_link: str | None = None
    evaluation: dict[str, Any] = Field(default_factory=dict)


class JobMatchResponse(BaseModel):
    goal: str
    location: str
    plan: list[str]
    resume: dict[str, Any]
    job_responses: list[JobEvaluation]
    message: str | None = None
