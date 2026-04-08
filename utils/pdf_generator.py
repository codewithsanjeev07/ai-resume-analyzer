from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def generate_pdf(data, file_path):
    doc = SimpleDocTemplate(file_path)
    styles = getSampleStyleSheet()

    content = []

    def add(text):
        content.append(Paragraph(text, styles["Normal"]))
        content.append(Spacer(1, 10))

    add(f"<b>Resume Score:</b> {data['score']}/100")
    add(f"<b>Match Score:</b> {data['similarity']}%")
    add(f"<b>Selection Probability:</b> {data['probability']}%")

    add("<b>Skills:</b>")
    add(", ".join(data["skills"]))

    add(f"<b>Matched Skills:</b> {data['matched']}")
    add(f"<b>Missing Skills:</b> {data['missing']}")

    add("<b>Suggestions:</b>")
    for s in data["suggestions"]:
        add(f"- {s}")

    add("<b>AI Feedback:</b>")
    add(data["ai_feedback"])

    doc.build(content)