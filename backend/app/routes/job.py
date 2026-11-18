
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.job_analyzer import analyze_job_description

router = APIRouter(
    prefix="/job",
    tags=["Job Description"]
)


class JobDescriptionRequest(BaseModel):
    description: str = Field(
        ...,
        min_length=20,
        max_length=20000
    )


@router.post("/analyze")
def analyze_job(request: JobDescriptionRequest):

    try:
        result = analyze_job_description(
            request.description
        )

        return {
            "message": "Job description analyzed successfully!",
            "analysis": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
