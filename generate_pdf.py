import sys, json
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.enums import TA_LEFT
from reportlab.platypus import Paragraph, Frame, Spacer
from reportlab.lib import colors


def draw_header(c, data, width):
    # name and title
    c.setFont("Helvetica-Bold", 18)
    c.drawString(20 * mm, 270 * mm, data.get("name", ""))
    c.setFont("Helvetica", 11)
    c.drawString(20 * mm, 262 * mm, data.get("title", ""))

    # contact info on right
    contact = data.get("contact", {})
    contact_items = []
    if contact.get("email"):
        contact_items.append(contact["email"])
    if contact.get("phone"):
        contact_items.append(contact["phone"])
    if contact.get("location"):
        contact_items.append(contact["location"])
    if contact.get("github"):
        contact_items.append(contact["github"])
    if contact.get("linkedin"):
        contact_items.append(contact["linkedin"])
    c.setFont("Helvetica", 8)
    y = 270 * mm
    for item in contact_items:
        text_width = c.stringWidth(item, "Helvetica", 8)
        c.drawString(width - 20 * mm - text_width, y, item)
        y -= 6 * mm


def build_resume(data, out_path):
    c = canvas.Canvas(out_path, pagesize=A4)
    width, height = A4

    draw_header(c, data, width)

    # Prepare a frame for the body
    frame_x = 20 * mm
    frame_y = 20 * mm
    frame_w = width - 40 * mm
    frame_h = 230 * mm
    frame = Frame(frame_x, frame_y, frame_w, frame_h, showBoundary=0)

    styles = getSampleStyleSheet()
    normal = styles["Normal"]
    normal.fontName = "Helvetica"
    normal.fontSize = 10
    normal.leading = 12

    story = []

    # Summary
    summary = data.get("summary")
    if summary:
        story.append(Paragraph("<b>Summary</b>", styles["Heading4"]))
        story.append(Paragraph(summary, normal))
        story.append(Spacer(1, 6))

    # Skills (inline)
    skills = data.get("skills", [])
    if skills:
        story.append(Paragraph("<b>Skills</b>", styles["Heading4"]))
        skill_str = ", ".join(skills)
        story.append(Paragraph(skill_str, normal))
        story.append(Spacer(1, 6))

    # Education
    edu = data.get("education", [])
    if edu:
        story.append(Paragraph("<b>Education</b>", styles["Heading4"]))
        for e in edu:
            heading = f"{e.get('degree','')} — {e.get('institution','')} ({e.get('start_end','')})"
            story.append(Paragraph(heading, normal))
            if e.get("details"):
                story.append(Paragraph(e.get("details"), normal))
        story.append(Spacer(1, 6))

    # Projects
    projects = data.get("projects", [])
    if projects:
        story.append(Paragraph("<b>Projects</b>", styles["Heading4"]))
        for p in projects:
            heading = f"{p.get('name','')} — <i>{p.get('stack','')}</i>"
            story.append(Paragraph(heading, normal))
            if p.get("description"):
                story.append(Paragraph(p.get("description"), normal))
        story.append(Spacer(1, 6))

    # Experience
    exp = data.get("experience", [])
    if exp:
        story.append(Paragraph("<b>Experience</b>", styles["Heading4"]))
        for e in exp:
            heading = (
                f"{e.get('role','')} — {e.get('company','')} ({e.get('start_end','')})"
            )
            story.append(Paragraph(heading, normal))
            if e.get("details"):
                story.append(Paragraph(e.get("details"), normal))
        story.append(Spacer(1, 6))

    # Certifications
    certs = data.get("certifications", [])
    if certs:
        story.append(Paragraph("<b>Certifications</b>", styles["Heading4"]))
        for citem in certs:
            story.append(Paragraph(citem, normal))
        story.append(Spacer(1, 6))

    frame.addFromList(story, c)

    # Footer
    c.setFont("Helvetica-Oblique", 8)
    c.drawCentredString(
        width / 2,
        10 * mm,
        "Generated with Resume Enhancer - customize it for your portfolio",
    )

    c.showPage()
    c.save()


def main():
    if len(sys.argv) < 3:
        print("Usage: python generate_pdf.py input.json output.pdf")
        return
    in_path = sys.argv[1]
    out_path = sys.argv[2]
    with open(in_path, "r", encoding="utf-8") as f:
        data = json.load(f)
    build_resume(data, out_path)
    print("Saved:", out_path)


if __name__ == "__main__":
    main()
