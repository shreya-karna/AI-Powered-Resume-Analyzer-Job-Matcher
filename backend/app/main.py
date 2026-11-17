
from fastapi import FastAPI
from app.routes.job import router as job_router
from app.routes.resume import router as resume_router

app = FastAPI(
    title="AI Resume Analyzer",
    description="AI-powered Resume Analysis and Job Matching System",
    version="1.0.0"
)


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