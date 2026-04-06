import re

# Simple skill extraction

def extract_skills(text):
    skills_list = [
        "python",
        "sql",
        "machine learning",
        "deep learning",
        "html",
        "css",
        "javascript",
        "java",
        "flask",
        "react",
        "node",
        "excel",
        "power bi",
        "network security"
    ]

    found_skills = []

    for skill in skills_list:
        if re.search(skill, text.lower()):
            found_skills.append(skill)

    return " ".join(found_skills)