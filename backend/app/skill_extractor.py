
import re


SKILLS_DATABASE = {
    "Programming Languages": [
        "Python", "Java", "C++", "C", "JavaScript",
        "TypeScript", "C#", "PHP", "Ruby", "Go"
    ],

    "Frontend Development": [
        "HTML", "CSS", "React", "Angular", "Vue",
        "Bootstrap", "Tailwind CSS"
    ],

    "Backend Development": [
        "FastAPI", "Django", "Flask", "Node.js",
        "Express.js", "Spring Boot"
    ],

    "Databases": [
        "MySQL", "PostgreSQL", "MongoDB", "SQLite",
        "Oracle", "Redis"
    ],

    "Data Science and AI": [
        "Machine Learning", "Deep Learning",
        "Natural Language Processing", "NLP",
        "TensorFlow", "PyTorch", "Pandas",
        "NumPy", "Scikit-learn"
    ],

    "Tools and Technologies": [
        "Git", "GitHub", "Docker", "Kubernetes",
        "Linux", "AWS", "Azure"
    ],

    "Core Computer Science": [
        "Data Structures", "Algorithms",
        "Object Oriented Programming",
        "Operating Systems", "Computer Networks"
    ]
}


def extract_skills(text: str) -> dict:
    """
    Extract skills from resume text using a predefined
    skills database and case-insensitive matching.
    """

    if not text or not text.strip():
        return {}

    extracted_skills = {}

    for category, skills in SKILLS_DATABASE.items():

        matched_skills = []

        for skill in skills:
            pattern = (
                r"(?<!\w)"
                + re.escape(skill)
                + r"(?!\w)"
            )

            if re.search(pattern, text, re.IGNORECASE):
                matched_skills.append(skill)

        if matched_skills:
            extracted_skills[category] = matched_skills

    return extracted_skills


def get_total_skills(extracted_skills: dict) -> int:
    """Return the total number of unique detected skills."""

    return sum(
        len(skills)
        for skills in extracted_skills.values()
    )
