from openai import OpenAI

client = OpenAI(api_key="YOUR_API_KEY")

def get_ai_suggestions(resume_text, job_desc):
    prompt = f"""
    You are an expert career coach.

    Analyze the resume and job description.

    Resume:
    {resume_text}

    Job Description:
    {job_desc}

    Give:
    1. Missing skills
    2. Resume improvement tips
    3. Specific actionable suggestions
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )

    return response.choices[0].message.content