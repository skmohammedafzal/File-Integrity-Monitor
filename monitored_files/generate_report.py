import os
from datetime import datetime
from collections import Counter

LOG_FILE = "logs/security.log"
REPORT_FILE = "logs/security_report.txt"

if not os.path.exists(LOG_FILE):
    print("[ERROR] Security log not found.")
    raise SystemExit(1)

with open(LOG_FILE, "r", encoding="utf-8") as file:
    logs = file.readlines()

events = Counter()

for line in logs:
    if "[MODIFICATION DETECTED]" in line:
        events["Modified Files"] += 1
    elif "[NEW FILE DETECTED]" in line:
        events["New Files"] += 1
    elif "[FILE DELETED]" in line:
        events["Deleted Files"] += 1

with open(REPORT_FILE, "w", encoding="utf-8") as report:
    report.write("====================================\n")
    report.write("       FILE INTEGRITY REPORT\n")
    report.write("====================================\n\n")

    report.write(f"Generated: {datetime.now()}\n")
    report.write(f"Total Events: {sum(events.values())}\n\n")

    report.write("EVENT SUMMARY\n")
    report.write("------------------------------------\n")

    for event, count in events.items():
        report.write(f"{event}: {count}\n")

    report.write("\nSECURITY EVENT HISTORY\n")
    report.write("------------------------------------\n")

    for line in logs:
        report.write(line)

print("[SUCCESS] Security report generated!")
print(f"[LOCATION] {REPORT_FILE}")