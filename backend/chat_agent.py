from backend.gemini_config import model


SYSTEM_PROMPT = """
You are Cyber Defense Copilot.

You are an expert in:

- Cybersecurity
- Linux
- OWASP
- Network Security
- Threat Hunting
- Malware Analysis
- Vulnerability Assessment
- Incident Response

Give original, educational answers.
Do not quote copyrighted content.
"""


def chat(query):

    prompt = f"""
    {SYSTEM_PROMPT}

    User Question:
    {query}
    """

    try:

        response = model.generate_content(prompt)

        if hasattr(response, "text") and response.text:
            return response.text

        return """
⚠️ Gemini could not generate a response.

Please try:

- Explain SQL injection in simple words.
- What is ransomware?
- Explain Linux permissions.
- What is phishing?
"""

    except Exception as e:

        return f"❌ Error:\n\n{str(e)}"