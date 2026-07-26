from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def create_report(data):

    doc = SimpleDocTemplate("ATS_Report.pdf")

    styles = getSampleStyleSheet()

    story = []

    story.append(Paragraph("<b>AI Resume ATS Report</b>", styles["Title"]))

    story.append(Paragraph(f"ATS Score: {data['score']}%", styles["Heading2"]))

    story.append(Paragraph("<b>Strengths</b>", styles["Heading2"]))

    for item in data["strengths"]:
        story.append(Paragraph(f"• {item}", styles["BodyText"]))

    story.append(Paragraph("<b>Missing Skills</b>", styles["Heading2"]))

    for item in data["missing"]:
        story.append(Paragraph(f"• {item}", styles["BodyText"]))

    story.append(Paragraph("<b>Resume Improvements</b>", styles["Heading2"]))

    for item in data["improvements"]:
        story.append(Paragraph(f"• {item}", styles["BodyText"]))

    story.append(Paragraph("<b>Interview Questions</b>", styles["Heading2"]))

    for q in data["questions"]:
        story.append(Paragraph(f"• {q}", styles["BodyText"]))

    doc.build(story)

    return "ATS_Report.pdf"