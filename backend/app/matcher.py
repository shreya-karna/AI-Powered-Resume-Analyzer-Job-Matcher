
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.skill_extractor import extract_skills


def match_resume_to_job(resume_text: str, job_description: str) -> dict:
    """
    Compare resume and job description using
    TF-IDF similarity and skill overlap.
    """

    if not resume_text or not resume_text.strip():
        raise ValueError("Resume text cannot be empty.")

    if not job_description or not job_description.strip():
        raise ValueError("Job description cannot be empty.")

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_description)

    resume_skill_set = {
        skill.lower()
        for skills in resume_skills.values()
        for skill in skills
    }

    job_skill_set = {
        skill.lower()
        for skills in job_skills.values()
        for skill in skills
    }

    matched_skills = sorted(resume_skill_set & job_skill_set)
    missing_skills = sorted(job_skill_set - resume_skill_set)

    if job_skill_set:
        skill_match_score = (
            len(matched_skills) / len(job_skill_set)
        ) * 100
    else:
        skill_match_score = 0.0

    vectorizer = TfidfVectorizer(
        stop_words="english"
    )

    tfidf_matrix = vectorizer.fit_transform(
        [resume_text, job_description]
    )

    text_similarity = cosine_similarity(
        tfidf_matrix[0:1],
        tfidf_matrix[1:2]
    )[0][0] * 100

    overall_match_score = (
        0.7 * skill_match_score
        + 0.3 * text_similarity
    )

    return {
        "overall_match_score": round(overall_match_score, 2),
        "skill_match_score": round(skill_match_score, 2),
        "text_similarity": round(text_similarity, 2),
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "total_matched_skills": len(matched_skills),
        "total_missing_skills": len(missing_skills)
    }
