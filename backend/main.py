from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from agent.service import evaluate_job_description
from backend.schemas import (
    JobDescriptionEvaluationRequest,
    JobDescriptionEvaluationResponse,
)


app = FastAPI(
    title="Autonomous Job Application Assistant API",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost:5173",
        "http://127.0.0.1:5173",
    ],
    allow_origin_regex=r"chrome-extension://.*",
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.post(
    "/api/evaluate-job-description",
    response_model=JobDescriptionEvaluationResponse,
)
def evaluate_job_description_endpoint(payload: JobDescriptionEvaluationRequest):
    try:
        return evaluate_job_description(
            job_description=payload.job_description,
            resume_latex=payload.resume_latex,
        )
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(
            status_code=500,
            detail="Failed to evaluate job description against the resume.",
        ) from exc