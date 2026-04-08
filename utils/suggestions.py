def generate_suggestions(resume_skills, job_skills, similarity):
    suggestions = []

    # Missing skills suggestion
    missing_skills = list(set(job_skills) - set(resume_skills))
    if missing_skills:
        suggestions.append(f"Add these missing skills: {', '.join(missing_skills)}")

    # Low similarity
    if similarity < 0.5:
        suggestions.append("Your resume is not aligned with the job description. Customize it based on the job role.")

    # Weak skill match
    if len(resume_skills) < 5:
        suggestions.append("Your resume has very few technical skills. Add more relevant skills.")

    # General improvement
    suggestions.append("Add projects with real-world impact.")
    suggestions.append("Use action verbs (developed, built, optimized).")
    suggestions.append("Quantify achievements (e.g., improved performance by 30%).")

    return suggestions