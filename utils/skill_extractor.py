SKILL_VARIATIONS = {
    "machine learning": ["ml", "machine learning"],
    "deep learning": ["dl", "deep learning"],
    "javascript": ["js", "javascript"],
    "python": ["python"],
}

def extract_skills(text):
    text = text.lower()
    found_skills = []

    for skill, variations in SKILL_VARIATIONS.items():
        for v in variations:
            if v in text:
                found_skills.append(skill)
                break

    return list(set(found_skills))