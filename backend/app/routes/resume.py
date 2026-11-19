
import json

from fastapi import APIRouter, UploadFile, File, HTTPException, Depends
from sqlalchemy.orm import Session

from app.parser import extract_resume_text
from app.skill_extractor import extract_skills, get_total_skills
from app.database.connection import get_db
from app.database.models import ResumeAnalysis

router = APIRouter(
    prefix="/resume",
    tags=["Resume"]
)


@router.post("/upload")
async def upload_resume(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    allowed_extensions = (".pdf", ".docx")

    if not file.filename or not file.filename.lower().endswith(allowed_extensions):
        raise HTTPException(
            status_code=400,
            detail="Only PDF and DOCX files are supported."
        )

    try:
        file_bytes = await file.read()

        if not file_bytes:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty."
            )

        if len(file_bytes) > 5 * 1024 * 1024:
            raise HTTPException(
                status_code=413,
                detail="File size must not exceed 5 MB."
            )

        extracted_text = extract_resume_text(
            file.filename,
            file_bytes
        )

        skills = extract_skills(extracted_text)

        resume_record = ResumeAnalysis(
            filename=file.filename,
            resume_text=extracted_text,
            extracted_skills=json.dumps(skills)
        )

        db.add(resume_record)
        db.commit()
        db.refresh(resume_record)

        return {
            "message": "Resume analyzed and saved successfully!",
            "resume_id": resume_record.id,
            "filename": file.filename,
            "extracted_text": extracted_text,
            "extracted_skills": skills,
            "total_skills": get_total_skills(skills)
        }

    except ValueError as error:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(error))

    except HTTPException:
        db.rollback()
        raise

    except Exception:
        db.rollback()
        raise HTTPException(
            status_code=500,
            detail="Unable to process and save the uploaded resume."
        )

    finally:
        await file.close()
