from collections import Counter

print("===================================")
print("      NETWORK PROTOCOL HUNT")
print("===================================")

network_logs = [
    "192.168.1.10 -> 192.168.1.20 : HTTP : PORT 80",
    "192.168.1.15 -> 8.8.8.8 : DNS : PORT 53",
    "192.168.1.20 -> 192.168.1.30 : HTTPS : PORT 443",
    "192.168.1.25 -> 192.168.1.40 : SSH : PORT 22",
    "192.168.1.30 -> 192.168.1.50 : FTP : PORT 21"
]

protocols = []

print("\nNetwork Traffic:")

for log in network_logs:
    print(log)

    protocol = log.split(":")[1].strip()
    protocols.append(protocol)

protocol_counts = Counter(protocols)

print("\nProtocol Summary:")

for protocol, count in protocol_counts.items():
    print(protocol, ":", count, "connection(s)")

print("\nSecurity Alerts:")

if "FTP" in protocols:
    print("[MEDIUM] FTP protocol detected")
    print("Recommendation: Use secure file transfer protocols when possible.")

if "HTTP" in protocols:
    print("[LOW] HTTP protocol detected")
    print("Recommendation: Prefer HTTPS for secure web communication.")

print("\nPort Information:")

for log in network_logs:
    if "PORT 21" in log:
        print("[MEDIUM] FTP port 21 detected")

    if "PORT 80" in log:
        print("[LOW] HTTP port 80 detected")

print("\nProtocol Hunt Completed.")