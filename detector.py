from collections import Counter
from datetime import datetime

THRESHOLD = 5
failed = Counter()

# Record when the report is generated
timestamp = datetime.now().astimezone().strftime(
    "%Y-%m-%d %H:%M:%S %Z"
)

# Read the login log
with open("auth.log") as f:
    for line in f:
        if "Failed login" in line:
            ip = line.split()[-1]
            failed[ip] += 1

# Create the report
report = [
    "Failed login report",
    f"Report generated: {timestamp}",
    "------------------------------"
]

for ip, count in failed.items():
    if count >= THRESHOLD:
        report.append(
            f"ALERT: {ip} had {count} failed logins "
            "(possible brute force)"
        )
    else:
        report.append(f"{ip}: {count} failed login(s)")

# Display results
for line in report:
    print(line)

# Automatically save report
with open("security-report.txt", "w") as file:
    file.write("\n".join(report) + "\n")

print("\nReport saved to security-report.txt")