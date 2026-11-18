
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.database.connection import Base


class ResumeAnalysis(Base):
    __tablename__ = "resume_analyses"

    id = Column(Integer, primary_key=True, index=True)

    filename = Column(String(255), nullable=False)

    resume_text = Column(Text, nullable=False)

    extracted_skills = Column(Text, nullable=True)

    job_description = Column(Text, nullable=True)

    match_score = Column(String(20), nullable=True)

    created_at = Column(
        DateTime(timezone=True),
        server_default=func.now()
    )
