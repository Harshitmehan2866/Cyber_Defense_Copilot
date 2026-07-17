from backend.gemini_config import model


SYSTEM_PROMPT = """
You are an experienced cybersecurity incident responder.

Generate a complete incident response plan following the NIST framework.

Include:

1. Incident summary
2. Detection and analysis
3. Containment
4. Eradication
5. Recovery
6. Lessons learned
7. Recommendations

Generate a professional report.
"""


def analyze_incident(incident_text):

    prompt = f"""
    {SYSTEM_PROMPT}

    Security Incident:

    {incident_text}
    """

    response = model.generate_content(prompt)

    return response.text