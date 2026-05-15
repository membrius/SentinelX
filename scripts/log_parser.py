import re

log_file = "logs/auth.log"

with open(log_file, "r") as file:
    logs = file.readlines()

failed_attempts = []

for line in logs:
    if "Failed password" in line:
        failed_attempts.append(line)

print(f"Failed Login Attempts: {len(failed_attempts)}")

for attempt in failed_attempts:
    print(attempt)