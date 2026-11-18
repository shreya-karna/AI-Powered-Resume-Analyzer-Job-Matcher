
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.matcher import match_resume_to_job

router = APIRouter(
    prefix="/match",
    tags=["Resume Matching"]
)


class MatchingRequest(BaseModel):
    resume_text: str = Field(
        ...,
        min_length=20
    )

    job_description: str = Field(
        ...,
        min_length=20
    )


@router.post("/")
def match_resume(request: MatchingRequest):

    try:
        result = match_resume_to_job(
            request.resume_text,
            request.job_description
        )

        return {
            "message": "Resume matching completed successfully!",
            "matching_results": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to match resume with job description."
        )
