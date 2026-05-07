from typing import Any

from pydantic import BaseModel, Field

class JobDescriptionEvaluationRequest(BaseModel):
    job_description: str = Field(..., min_length=10, description="Job description text scraped from the page.")
    resume_latex: str = Field(..., min_length=10, description="The resume contents in LaTeX format.")


class JobDescriptionEvaluationResponse(BaseModel):
    job_description: str
    resume: dict[str, Any]
    evaluation: dict[str, Any]