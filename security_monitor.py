"""
Security Log Intelligence

Author: Dr. Mustafa Simsek
"""

logs = [
    "INFO User login",
    "WARNING Multiple login attempts",
    "ERROR Failed authentication",
    "ERROR Failed authentication"
]


def analyze_logs(log_entries):

    warnings = 0
    errors = 0

    for log in log_entries:

        if "WARNING" in log:
            warnings += 1

        if "ERROR" in log:
            errors += 1

    return warnings, errors


if __name__ == "__main__":

    warnings, errors = analyze_logs(logs)

    print("Warnings:", warnings)
    print("Errors:", errors)

    if errors >= 2:
        print("Potential Security Incident")
