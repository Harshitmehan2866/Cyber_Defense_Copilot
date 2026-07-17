from backend.gemini_config import model


SYSTEM_PROMPT = """
You are an experienced SOC analyst.

Responsibilities:

- Analyze logs
- Detect suspicious activities
- Detect brute force attacks
- Estimate severity
- Map findings to MITRE ATT&CK
- Give remediation recommendations

Generate a professional report.
"""


def analyze_logs(log_text):

    prompt = f"""
    {SYSTEM_PROMPT}

    Logs:

    {log_text}
    """

    response = model.generate_content(
        prompt
    )

    return response.text