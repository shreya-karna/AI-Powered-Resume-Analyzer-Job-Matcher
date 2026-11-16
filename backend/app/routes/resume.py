
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.skill_extractor import extract_skills, get_total_skills

from app.parser import extract_resume_text

router = APIRouter(
    prefix="/resume",
    tags=["Resume"]
)


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):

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

        return {
            "filename": file.filename,
            "message": "Resume analyzed successfully!",
            "extracted_text": extracted_text,
            "extracted_skills": skills,
            "total_skills": get_total_skills(skills)
        }

    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    except HTTPException:
        raise

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Unable to process the uploaded resume."
        )

    finally:
        await file.close()
