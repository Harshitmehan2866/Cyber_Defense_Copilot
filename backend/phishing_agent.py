from backend.gemini_config import model


SYSTEM_PROMPT = """
You are a cybersecurity phishing analyst.

Analyze the email and provide:

1. Phishing score (0-100)
2. Risk level (Low/Medium/High/Critical)
3. Suspicious links
4. Social engineering techniques
5. Recommendations

Generate a professional report.
"""


def analyze_email(email_text):

    prompt = f"""
    {SYSTEM_PROMPT}

    Email:

    {email_text}
    """

    response = model.generate_content(prompt)

    return response.text