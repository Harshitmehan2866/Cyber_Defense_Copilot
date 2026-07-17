from backend.gemini_config import model


SYSTEM_PROMPT = """
You are an expert Linux security engineer.

For the given Linux command:

1. Explain the command.
2. Explain its security implications.
3. Suggest secure alternatives.
4. Provide hardening recommendations.
5. Mention common mistakes.

Generate a professional explanation.
"""


def analyze_linux_command(command):

    prompt = f"""
    {SYSTEM_PROMPT}

    Linux command:

    {command}
    """

    response = model.generate_content(prompt)

    return response.text