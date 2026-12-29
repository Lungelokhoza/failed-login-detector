from collections import Counter
THRESHOLD = 5
failed = Counter()
with open("auth.log") as f:
    for line in f:
        if "Failed login" in line:
            ip = line.split()[-1]
            failed[ip] += 1
print("Failed login report")
for ip, count in failed.items():
    if count >= THRESHOLD:
        print(f"ALERT: {ip} had {count} failed logins (possible brute force)")
    else:
        print(f"{ip}: {count} failed login(s)")
