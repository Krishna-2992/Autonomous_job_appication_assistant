from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware

from agent.service import evaluate_job_matches
from backend.schemas import JobMatchRequest, JobMatchResponse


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
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.post("/api/job-match", response_model=JobMatchResponse)
def job_match(payload: JobMatchRequest):
    try:
        return evaluate_job_matches(
            goal=payload.goal,
            location=payload.location,
            limit=payload.limit,
            resume_path=payload.resume_path,
        )
    except RuntimeError as exc:
        raise HTTPException(status_code=500, detail=str(exc)) from exc
    except Exception as exc:
        raise HTTPException(status_code=500, detail="Failed to evaluate job matches.") from exc
