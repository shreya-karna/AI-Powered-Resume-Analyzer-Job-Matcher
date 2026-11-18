
from app.skill_gap import analyze_skill_gap


LEARNING_RESOURCES = {
    "Python": {
        "category": "Programming",
        "recommendation": "Practice Python programming and problem-solving.",
        "resource": "https://docs.python.org/3/tutorial/"
    },
    "FastAPI": {
        "category": "Backend Development",
        "recommendation": "Learn REST API development using FastAPI.",
        "resource": "https://fastapi.tiangolo.com/tutorial/"
    },
    "React": {
        "category": "Frontend Development",
        "recommendation": "Learn React components, hooks and state management.",
        "resource": "https://react.dev/learn"
    },
    "PostgreSQL": {
        "category": "Database",
        "recommendation": "Practice SQL queries and database design.",
        "resource": "https://www.postgresql.org/docs/"
    },
    "Docker": {
        "category": "DevOps",
        "recommendation": "Learn Docker containers and image management.",
        "resource": "https://docs.docker.com/get-started/"
    },
    "AWS": {
        "category": "Cloud Computing",
        "recommendation": "Explore AWS cloud services and deployment.",
        "resource": "https://aws.amazon.com/getting-started/"
    },
    "Machine Learning": {
        "category": "Artificial Intelligence",
        "recommendation": "Study machine learning fundamentals and practical projects.",
        "resource": "https://scikit-learn.org/stable/tutorial/"
    },
    "Git": {
        "category": "Tools",
        "recommendation": "Practice version control and collaborative workflows.",
        "resource": "https://git-scm.com/doc"
    },
    "Java": {
        "category": "Programming",
        "recommendation": "Practice Java programming and object-oriented concepts.",
        "resource": "https://dev.java/learn/"
    },
    "JavaScript": {
        "category": "Programming",
        "recommendation": "Study modern JavaScript and asynchronous programming.",
        "resource": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide"
    }
}


def generate_recommendations(
    resume_text: str,
    job_description: str
) -> dict:

    skill_gap = analyze_skill_gap(
        resume_text,
        job_description
    )

    missing_skills = skill_gap["missing_skills"]

    recommendations = []

    for skill in missing_skills:
        resource = LEARNING_RESOURCES.get(skill)

        if resource:
            recommendations.append({
                "skill": skill,
                **resource
            })

        else:
            recommendations.append({
                "skill": skill,
                "category": "General",
                "recommendation": (
                    f"Study {skill} and build a practical project "
                    "to demonstrate your knowledge."
                ),
                "resource": None
            })

    return {
        "missing_skills": missing_skills,
        "total_recommendations": len(recommendations),
        "recommendations": recommendations
    }
