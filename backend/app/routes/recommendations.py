
from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, Field

from app.recommender import generate_recommendations

router = APIRouter(
    prefix="/recommendations",
    tags=["Skill Recommendations"]
)


class RecommendationRequest(BaseModel):
    resume_text: str = Field(..., min_length=20)
    job_description: str = Field(..., min_length=20)


@router.post("/generate")
def get_recommendations(request: RecommendationRequest):

    try:
        result = generate_recommendations(
            request.resume_text,
            request.job_description
        )

        return {
            "message": "Recommendations generated successfully!",
            "recommendation_results": result
        }

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to generate recommendations."
        )
