
import json

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.database.models import ResumeAnalysis

router = APIRouter(
    prefix="/history",
    tags=["Resume History"]
)


@router.get("/resumes")
def get_resume_history(db: Session = Depends(get_db)):

    try:
        resumes = (
            db.query(ResumeAnalysis)
            .order_by(ResumeAnalysis.created_at.desc())
            .all()
        )

        return {
            "total_resumes": len(resumes),
            "resumes": [
                {
                    "id": resume.id,
                    "filename": resume.filename,
                    "extracted_skills": (
                        json.loads(resume.extracted_skills)
                        if resume.extracted_skills else {}
                    ),
                    "created_at": resume.created_at
                }
                for resume in resumes
            ]
        }

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to retrieve resume history."
        )



@router.get("/resumes/{resume_id}")
def get_resume_by_id(
    resume_id: int,
    db: Session = Depends(get_db)
):

    resume = (
        db.query(ResumeAnalysis)
        .filter(ResumeAnalysis.id == resume_id)
        .first()
    )

    if not resume:
        raise HTTPException(
            status_code=404,
            detail="Resume not found."
        )

    return {
        "id": resume.id,
        "filename": resume.filename,
        "resume_text": resume.resume_text,
        "extracted_skills": (
            json.loads(resume.extracted_skills)
            if resume.extracted_skills else {}
        ),
        "job_description": resume.job_description,
        "match_score": resume.match_score,
        "created_at": resume.created_at
    }
