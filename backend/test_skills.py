
from app.skill_extractor import extract_skills, get_total_skills

sample_resume = """
I am a Python developer with experience in
FastAPI, React, PostgreSQL, Docker and Git.
I also understand Data Structures and Algorithms.
"""

skills = extract_skills(sample_resume)

print("Extracted Skills:")

for category, skill_list in skills.items():
    print(f"\n{category}:")
    for skill in skill_list:
        print("-", skill)

print("\nTotal Skills:", get_total_skills(skills))

assert "Python" in skills["Programming Languages"]
assert "FastAPI" in skills["Backend Development"]
assert get_total_skills(skills) == 7
