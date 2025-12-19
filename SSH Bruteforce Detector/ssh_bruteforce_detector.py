import re
from collections import defaultdict

LOG_FILE = "/var/log/auth.log"
THRESHOLD = 3

# Match IPv4 and IPv6 addresses
IP_REGEX = re.compile(r'from\s+([0-9a-fA-F:.]+)')

failed_attempts = defaultdict(int)

with open(LOG_FILE, "r") as file:
    for line in file:
        if "Failed password" in line:
            match = IP_REGEX.search(line)
            if match:
                ip = match.group(1)
                failed_attempts[ip] += 1

print("\n=== Suspicious SSH Activity ===")
for ip, count in failed_attempts.items():
    if count >= THRESHOLD:
        print(f"IP: {ip} | Failed Attempts: {count}")
