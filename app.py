from flask import Flask, render_template, request
import os
from utils.parser import extract_text_from_pdf
from utils.skill_extractor import extract_skills
from models.matcher import get_similarity
from models.predictor import predict_selection
from utils.suggestions import generate_suggestions
from utils.ai_suggestions import get_ai_suggestions  
from models.scorer import calculate_resume_score
from utils.pdf_generator import generate_pdf
from flask import send_file


 # ✅ ADD THIS

app = Flask(__name__)
UPLOAD_FOLDER = "uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

# ✅ Ensure folder exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/upload", methods=["POST"])
def upload_resume():

    if "resume" not in request.files:
        return "No file uploaded"

    file = request.files["resume"]
    job_desc = request.form.get("job_desc")

    if not job_desc or job_desc.strip() == "":
        return "Job description is required"

    if file.filename == "":
        return "No selected file"

    if not file.filename.lower().endswith(".pdf"):
        return "Only PDF files are allowed"

    file_path = os.path.join(app.config["UPLOAD_FOLDER"], file.filename)
    file.save(file_path)

    resume_text = extract_text_from_pdf(file_path)

    if not resume_text:
        return "Could not extract text from PDF"

    # Limit size
    resume_text = resume_text[:3000]
    job_desc = job_desc[:2000]

    resume_skills = extract_skills(resume_text)
    job_skills = extract_skills(job_desc)

    similarity = get_similarity(resume_text, job_desc)

    matched_skills = len(set(resume_skills) & set(job_skills))
    missing_skills = len(set(job_skills) - set(resume_skills))

    probability = predict_selection(similarity, matched_skills, missing_skills)

    resume_score = calculate_resume_score(
    similarity,
    matched_skills,
    missing_skills,
    resume_text
)

    suggestions = generate_suggestions(resume_skills, job_skills, similarity)

    # AI Suggestions (safe)
    try:
        ai_feedback = get_ai_suggestions(resume_text, job_desc)
    except Exception as e:
        print("AI Error:", e)
        ai_feedback = "AI feedback not available."

    return render_template(
    "result.html",
    text=resume_text,
    skills=resume_skills,
    similarity=round(similarity * 100, 2),
    probability=probability,
    matched=matched_skills,
    missing=missing_skills,
    suggestions=suggestions,
    ai_feedback=ai_feedback,
    resume_score=resume_score   # ✅ ADD THIS
)

@app.route("/download")
def download_report():

    suggestions_raw = request.args.get("suggestions")
    skills_raw = request.args.get("skills")

    data = {
        "score": request.args.get("score"),
        "similarity": request.args.get("similarity"),
        "probability": request.args.get("probability"),
        "skills": skills_raw.split(",") if skills_raw else [],
        "matched": request.args.get("matched"),
        "missing": request.args.get("missing"),
        "suggestions": suggestions_raw.split("|") if suggestions_raw else [],
        "ai_feedback": "AI feedback not included in report"
    }

    file_path = "report.pdf"
    generate_pdf(data, file_path)

    return send_file(file_path, as_attachment=True)
if __name__ == "__main__":
    app.run(debug=True)