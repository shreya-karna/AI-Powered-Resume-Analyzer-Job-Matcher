
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.skill_gap import analyze_skill_gap

router = APIRouter(
    prefix="/skill-gap",
    tags=["Skill Gap Analysis"]
)


class SkillGapRequest(BaseModel):
    resume_text: str = Field(..., min_length=20)
    job_description: str = Field(..., min_length=20)


@router.post("/analyze")
def analyze_gap(request: SkillGapRequest):
    try:
        result = analyze_skill_gap(
            request.resume_text,
            request.job_description
        )

        return {
            "message": "Skill gap analysis completed successfully!",
            "skill_gap_analysis": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )
