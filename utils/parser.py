import re


def parse_logs(log_text):

    lines = log_text.split("\n")

    failed = 0
    success = 0

    failed_ips = []

    parsed_logs = []

    pattern = r"(\w+\s+\d+\s+\d+:\d+:\d+).*from\s+([\d\.]+)"

    for line in lines:

        if "Failed password" in line:
            failed += 1

        if "Accepted password" in line:
            success += 1

        match = re.search(pattern, line)

        if match:

            timestamp = match.group(1)
            ip = match.group(2)

            parsed_logs.append(
                {
                    "timestamp": timestamp,
                    "ip": ip
                }
            )

            if "Failed password" in line:
                failed_ips.append(ip)

    return {
        "total_logs": len(lines),
        "failed": failed,
        "success": success,
        "failed_ips": list(set(failed_ips)),
        "parsed_logs": parsed_logs
    }