# Cybersecurity Log Analysis Project

logs = [
    "192.168.1.1 - SUCCESS - 10:00",
    "192.168.1.2 - FAILED - 10:01",
    "192.168.1.2 - FAILED - 10:02",
    "192.168.1.3 - SUCCESS - 10:03",
    "192.168.1.2 - FAILED - 10:04",
    "192.168.1.4 - FAILED - 10:05",
    "192.168.1.4 - FAILED - 10:06"
]

failed_attempts = {}

for log in logs:
    ip, status, time = log.split(" - ")

    if status == "FAILED":
        if ip in failed_attempts:
            failed_attempts[ip] += 1
        else:
            failed_attempts[ip] = 1

print("=== Suspicious Activity Report ===")

for ip, count in failed_attempts.items():
    if count >= 2:
        print(f"ALERT: {ip} has {count} failed login attempts")
