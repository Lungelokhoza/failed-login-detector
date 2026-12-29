from collections import Counter

THRESHOLD = 5
failed = Counter()

with open("auth.log") as f:
    for line in f:
        if "Failed login" in line:
            ip = line.split()[-1]
            failed[ip] += 1

report = ["Failed login report"]

for ip, count in failed.items():
    if count >= THRESHOLD:
        report.append(
            f"ALERT: {ip} had {count} failed logins (possible brute force)"
        )
    else:
        report.append(f"{ip}: {count} failed login(s)")

# Display the results in the terminal
for line in report:
    print(line)

# Automatically save the results to a text file
with open("security-report.txt", "w") as file:
    file.write("\n".join(report) + "\n")

print("\nReport saved to security-report.txt")