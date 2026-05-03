# Simple Log Analysis Project

logs = [
    "192.168.1.1 - SUCCESS",
    "192.168.1.2 - FAILED",
    "192.168.1.2 - FAILED",
    "192.168.1.3 - SUCCESS",
    "192.168.1.2 - FAILED",
]

failed_attempts = {}

for log in logs:
    ip, status = log.split(" - ")
    
    if status == "FAILED":
        if ip in failed_attempts:
            failed_attempts[ip] += 1
        else:
            failed_attempts[ip] = 1

print("Suspicious Activity Report:")
for ip, count in failed_attempts.items():
    if count >= 2:
        print(f"{ip} has {count} failed attempts")
