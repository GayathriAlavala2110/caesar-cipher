from collections import Counter

print("===================================")
print("       SOC SIMULATION TOOL")
print("===================================")

# Read security logs
with open("security_logs.txt", "r") as file:
    logs = file.readlines()

failed_ips = []

# Analyze security logs
for log in logs:

    if "LOGIN_FAILED" in log:
        parts = log.split()

        for part in parts:
            if part.startswith("ip="):
                ip = part.split("=")[1]
                failed_ips.append(ip)

# Count failed login attempts
ip_counts = Counter(failed_ips)

print("\nSecurity Alerts:")

for ip, count in ip_counts.items():

    if count >= 3:
        print("\n[HIGH] Possible Brute-Force Attack")
        print("IP Address:", ip)
        print("Failed Attempts:", count)

    else:
        print("\n[LOW] Failed Login Detected")
        print("IP Address:", ip)
        print("Failed Attempts:", count)

# Check unauthorized access
for log in logs:

    if "UNAUTHORIZED_ACCESS" in log:
        parts = log.split()

        user = "unknown"
        ip = "unknown"

        for part in parts:

            if part.startswith("user="):
                user = part.split("=")[1]

            if part.startswith("ip="):
                ip = part.split("=")[1]

        print("\n[CRITICAL] Unauthorized Access Detected")
        print("User:", user)
        print("IP Address:", ip)

print("\nSOC monitoring completed.")