
import json
import os
from datetime import datetime
from hash_generator import generate_hash

MONITOR_FOLDER = "monitored_files"
BASELINE_FILE = "baseline.json"
LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "security.log")


def write_log(message):

    os.makedirs(LOG_FOLDER, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a") as file:
        file.write(f"[{timestamp}] {message}\n")

    print(message)


def scan_files():

    current_files = {}

    for root, dirs, files in os.walk(MONITOR_FOLDER):

        for filename in files:

            file_path = os.path.join(root, filename)

            current_files[file_path] = generate_hash(file_path)

    return current_files


def monitor_folder():

    if not os.path.isdir(MONITOR_FOLDER):
        print("[ERROR] Monitoring folder not found!")
        return

    current_files = scan_files()

    if not os.path.exists(BASELINE_FILE):

        with open(BASELINE_FILE, "w") as file:
            json.dump(current_files, file, indent=4)

        print("[SUCCESS] Baseline created!")
        print("Files monitored:", len(current_files))
        return

    with open(BASELINE_FILE, "r") as file:
        original_files = json.load(file)

    # Detect new files
    for file_path in current_files:

        if file_path not in original_files:
            write_log(f"[NEW FILE DETECTED] {file_path}")

    # Detect deleted files
    for file_path in original_files:

        if file_path not in current_files:
            write_log(f"[FILE DELETED] {file_path}")

    # Detect modifications
    for file_path in current_files:

        if file_path in original_files:

            if current_files[file_path] != original_files[file_path]:
                write_log(f"[MODIFICATION DETECTED] {file_path}")

    print("\nFolder scan completed!")


print("====================================")
print("       FILE INTEGRITY MONITOR")
print("====================================")

monitor_folder()
