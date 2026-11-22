from fastapi import FastAPI
from app.routes.job import router as job_router
from app.routes.resume import router as resume_router
from app.routes.matching import router as matching_router
from app.routes.skill_gap import router as skill_gap_router
from app.routes.recommendations import router as recommendations_router
from app.database.connection import engine, Base
from app.database import models
from app.routes.history import router as history_router
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(
    title="AI Resume Analyzer",
    description="AI-powered Resume Analysis and Job Matching System",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

Base.metadata.create_all(bind=engine)

@app.get("/")
def home():
    return {
        "message": "Welcome to AI Resume Analyzer!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {"status": "healthy"}


app.include_router(resume_router)
app.include_router(job_router)
app.include_router(matching_router)
app.include_router(skill_gap_router)
app.include_router(recommendations_router)
app.include_router(history_router)