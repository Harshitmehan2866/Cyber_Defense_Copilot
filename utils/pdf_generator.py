from fpdf import FPDF
import os
import time


def generate_pdf(report_text):

    pdf = FPDF()

    pdf.add_page()

    # Title
    pdf.set_font("Arial", "B", 16)

    pdf.cell(
        200,
        10,
        txt="Cyber Defense Copilot Report",
        ln=True,
        align="C"
    )

    pdf.ln(10)

    # Date
    pdf.set_font(
        "Arial",
        size=10
    )

    pdf.cell(
        200,
        10,
        txt=f"Generated at: {time.ctime()}",
        ln=True
    )

    pdf.ln(5)

    # Content
    pdf.set_font(
        "Arial",
        size=12
    )

    lines = report_text.split("\n")

    for line in lines:

        line = line.encode(
            "latin-1",
            "replace"
        ).decode(
            "latin-1"
        )

        try:

            pdf.multi_cell(
                0,
                8,
                txt=line
            )

        except Exception:

            continue

    # Create reports folder
    os.makedirs(
        "reports",
        exist_ok=True
    )

    # Unique filename
    filename = f"report_{int(time.time())}.pdf"

    path = os.path.join(
        "reports",
        filename
    )

    pdf.output(path)

    return path