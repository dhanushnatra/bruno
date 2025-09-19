from fpdf import FPDF
from ..models.build import BuildRequest
from pathlib import Path
def generate_resume(filename : Path, build_request: BuildRequest):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.set_font("Arial", 'B', 16)
    pdf.cell(0, 10, build_request.personal_info.name, ln=True, align='C')
    pdf.set_font("Arial", 'I', 12)
    pdf.cell(0, 10, build_request.personal_info.role, ln=True, align='C')
    pdf.ln(10)
    pdf.set_font("Arial", '', 12)
    pdf.multi_cell(0, 10, build_request.personal_info.email + " | " + (build_request.personal_info.phone or ""))
    pdf.ln(10)
    # Experience Section
    if build_request.experiences:
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, "Experience", ln=True)
        pdf.set_font("Arial", '', 12)
        for exp in build_request.experiences:
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, f"{exp.role} at {exp.company} ({exp.start_date} - {exp.end_date or 'Present'})", ln=True)
            pdf.set_font("Arial", '', 12)
            if exp.description:
                pdf.multi_cell(0, 10, exp.description)
            pdf.ln(5)
        pdf.ln(5)
    # Education Section
    if build_request.education:
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, "Education", ln=True)
        pdf.set_font("Arial", '', 12)
        for edu in build_request.education:
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, f"{edu.institution} ({edu.start_date} - {edu.end_date or 'Present'})", ln=True)
            pdf.set_font("Arial", 'I', 12)
            pdf.cell(0, 10, f"{edu.degree} in {edu.field} with {edu.grade}", ln=True)
            pdf.set_font("Arial", '', 12)
        pdf.ln(5)
    # Skills Section
    if build_request.skills:

        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, "Skills", ln=True)
        pdf.set_font("Arial", '', 12)
        pdf.cell(0, 10, ', '.join([skill for skill in build_request.skills]), ln=True)
    # Achievements Section
    if build_request.achievements:
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, "Achievements", ln=True)
        pdf.set_font("Arial", '', 12)
        pdf.cell(0, 10, ', '.join([ach for ach in build_request.achievements]), ln=True)
        pdf.ln(5)
    # Projects Section
    if build_request.projects:
        pdf.set_font("Arial", 'B', 14)
        pdf.cell(0, 10, "Projects", ln=True)
        pdf.set_font("Arial", '', 12)
        for proj in build_request.projects:
            pdf.set_font("Arial", 'B', 12)
            pdf.cell(0, 10, proj.title, ln=True)
            pdf.set_font("Arial", '', 12)
            if proj.description:
                pdf.multi_cell(0, 10, proj.description)
            if proj.link:
                pdf.set_text_color(0, 0, 255)
                pdf.cell(0, 10, proj.link, ln=True, link=proj.link)
                pdf.set_text_color(0, 0, 0)
            pdf.ln(5)
    pdf.output(filename)
    print(f"Resume generated and saved to {filename}")
    return str(filename.relative_to(Path(__file__).parent.parent.parent / "generated"))
