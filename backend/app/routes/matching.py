
from fastapi import APIRouter, HTTPException, Depends
from pydantic import BaseModel, Field
from sqlalchemy.orm import Session

from app.matcher import match_resume_to_job
from app.database.connection import get_db
from app.database.models import ResumeAnalysis

router = APIRouter(
    prefix="/match",
    tags=["Resume Matching"]
)


class MatchingRequest(BaseModel):
    resume_id: int
    job_description: str = Field(..., min_length=20)


@router.post("/")
def match_resume(
    request: MatchingRequest,
    db: Session = Depends(get_db)
):
    try:
        resume = (
            db.query(ResumeAnalysis)
            .filter(ResumeAnalysis.id == request.resume_id)
            .first()
        )

        if not resume:
            raise HTTPException(
                status_code=404,
                detail="Resume not found."
            )

        result = match_resume_to_job(
            resume.resume_text,
            request.job_description
        )

        resume.job_description = request.job_description
        resume.match_score = str(
            result["overall_match_score"]
        )

        db.commit()
        db.refresh(resume)

        return {
            "message": "Resume matching completed and saved!",
            "resume_id": resume.id,
            "matching_results": result
        }

    except HTTPException:
        raise

    except ValueError as error:
        db.rollback()
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to match resume with job description."
        )
