
import re
from app.skill_extractor import extract_skills


def analyze_job_description(description: str) -> dict:
    """
    Analyze a job description and extract relevant skills,
    keywords, and experience requirements.
    """

    if not description or not description.strip():
        raise ValueError("Job description cannot be empty.")

    skills = extract_skills(description)

    # Extract experience requirements
    experience_pattern = (
        r"(\d+)\+?\s*(?:years?|yrs?)\s*(?:of\s*)?"
        r"(?:experience|exp)"
    )

    experience_matches = re.findall(
        experience_pattern,
        description,
        re.IGNORECASE
    )

    experience_required = (
        max(map(int, experience_matches))
        if experience_matches else None
    )

    # Identify employment-related keywords
    keywords = [
        "internship",
        "full-time",
        "part-time",
        "remote",
        "hybrid",
        "onsite",
        "entry-level",
        "senior",
        "junior"
    ]

    detected_keywords = [
        keyword
        for keyword in keywords
        if re.search(
            r"(?<!\w)" + re.escape(keyword) + r"(?!\w)",
            description,
            re.IGNORECASE
        )
    ]

    total_skills = sum(
        len(skill_list)
        for skill_list in skills.values()
    )

    return {
        "job_description": description,
        "required_skills": skills,
        "total_required_skills": total_skills,
        "experience_required": experience_required,
        "job_keywords": detected_keywords
    }
