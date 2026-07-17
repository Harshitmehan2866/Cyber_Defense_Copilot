def get_severity(failed_count):

    if failed_count >= 5:
        return "🔴 Critical"

    elif failed_count >= 3:
        return "🟠 High"

    elif failed_count >= 1:
        return "🟡 Medium"

    else:
        return "🟢 Low"