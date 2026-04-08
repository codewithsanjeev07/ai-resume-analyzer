def calculate_resume_score(similarity, matched_skills, missing_skills, resume_text):
    
    score = 0

    # 1. Similarity (40%)
    score += similarity * 40   # similarity already 0–1

    # 2. Skill match (30%)
    total_skills = matched_skills + missing_skills
    if total_skills > 0:
        skill_score = matched_skills / total_skills
        score += skill_score * 30

    # 3. Missing skills penalty (20%)
    if total_skills > 0:
        penalty = (missing_skills / total_skills) * 20
        score -= penalty

    # 4. Resume length (10%)
    length = len(resume_text.split())
    if length > 300:
        score += 10
    elif length > 150:
        score += 7
    else:
        score += 3

    return round(max(0, min(score, 100)), 2)