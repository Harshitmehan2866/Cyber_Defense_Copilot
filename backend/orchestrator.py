from backend.soc_agent import analyze_logs
from backend.phishing_agent import analyze_email
from backend.vulnerability_agent import analyze_vulnerability
from backend.linux_agent import analyze_linux_command
from backend.incident_agent import analyze_incident
from backend.chat_agent import chat


def route_request(task, data):

    task = task.lower()

    agents = {
        "soc": analyze_logs,
        "phishing": analyze_email,
        "vulnerability": analyze_vulnerability,
        "linux": analyze_linux_command,
        "incident": analyze_incident,
        "chat": chat
    }

    if task in agents:
        return agents[task](data)

    return "No suitable agent found."