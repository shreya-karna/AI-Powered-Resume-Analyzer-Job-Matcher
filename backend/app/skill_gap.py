
from app.skill_extractor import extract_skills


def analyze_skill_gap(resume_text: str, job_description: str) -> dict:
    """
    Compare resume skills with job requirements
    and identify skill gaps.
    """

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    resume_skill_set = {
        skill
        for skills in resume_skills.values()
        for skill in skills
    }

    job_skill_set = {
        skill
        for skills in job_skills.values()
        for skill in skills
    }

    matched_skills = sorted(resume_skill_set & job_skill_set)
    missing_skills = sorted(job_skill_set - resume_skill_set)
    extra_skills = sorted(resume_skill_set - job_skill_set)

    total_required = len(job_skill_set)

    match_percentage = (
        len(matched_skills) / total_required * 100
        if total_required else 0.0
    )

    return {
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "extra_skills": extra_skills,
        "total_resume_skills": len(resume_skill_set),
        "total_required_skills": total_required,
        "skill_match_percentage": round(match_percentage, 2)
    }
