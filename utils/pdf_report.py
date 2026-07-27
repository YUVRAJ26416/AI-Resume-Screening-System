import os
from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_pdf(
    filename,
    role,
    ats_score,
    skills,
    missing_skills,
    feedback,
    suggestions
):
    
    os.makedirs("reports", exist_ok=True)
    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(filename)

    story = []

    story.append(Paragraph("<b>AI Resume Screening Report</b>", styles["Title"]))

    story.append(Paragraph(f"<b>Recommended Role:</b> {role}", styles["BodyText"]))
    story.append(Paragraph(f"<b>ATS Score:</b> {ats_score}%", styles["BodyText"]))

    story.append(Paragraph("<b>Detected Skills</b>", styles["Heading2"]))

    for skill in skills:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    story.append(Paragraph("<b>Missing Skills</b>", styles["Heading2"]))

    for skill in missing_skills:
        story.append(Paragraph(f"• {skill}", styles["BodyText"]))

    story.append(Paragraph("<b>Feedback</b>", styles["Heading2"]))
    story.append(Paragraph(feedback, styles["BodyText"]))

    story.append(Paragraph("<b>Suggestions</b>", styles["Heading2"]))

    for suggestion in suggestions:
        story.append(Paragraph(f"• {suggestion}", styles["BodyText"]))

    doc.build(story)