
import os
import json
import time
from datetime import datetime
from watchdog.observers import Observer
from watchdog.events import FileSystemEventHandler
from hash_generator import generate_hash

MONITOR_FOLDER = "monitored_files"
BASELINE_FILE = "baseline.json"
LOG_FILE = "logs/security.log"


def load_baseline():
    with open(BASELINE_FILE, "r") as file:
        return json.load(file)


def save_baseline(baseline):
    with open(BASELINE_FILE, "w") as file:
        json.dump(baseline, file, indent=4)


def write_log(message):
    os.makedirs("logs", exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(f"[{timestamp}] {message}\n")

    print(message)


class SecurityMonitor(FileSystemEventHandler):

    def __init__(self):
        self.baseline = load_baseline()

    def on_modified(self, event):
        if event.is_directory:
            return

        time.sleep(0.3)

        path = os.path.normpath(os.path.relpath(event.src_path))

        if not os.path.isfile(path):
            return

        current_hash = generate_hash(path)
        original_hash = self.baseline.get(path)

        if original_hash is None:
            self.baseline[path] = current_hash
            save_baseline(self.baseline)
            write_log(f"[NEW FILE DETECTED] {path}")

        elif current_hash != original_hash:
            write_log(f"[MODIFICATION DETECTED] {path}")
            self.baseline[path] = current_hash
            save_baseline(self.baseline)

    def on_created(self, event):
        if event.is_directory:
            return

        time.sleep(0.3)

        path = os.path.normpath(os.path.relpath(event.src_path))

        if os.path.isfile(path):
            current_hash = generate_hash(path)

            if path not in self.baseline:
                self.baseline[path] = current_hash
                save_baseline(self.baseline)
                write_log(f"[NEW FILE DETECTED] {path}")

    def on_deleted(self, event):
        if event.is_directory:
            return

        path = os.path.normpath(os.path.relpath(event.src_path))

        if path in self.baseline:
            del self.baseline[path]
            save_baseline(self.baseline)
            write_log(f"[FILE DELETED] {path}")


if __name__ == "__main__":

    print("====================================")
    print("    FILE INTEGRITY MONITOR")
    print("====================================")

    if not os.path.isfile(BASELINE_FILE):
        print("[ERROR] Baseline missing. Create baseline first.")
        raise SystemExit(1)

    observer = Observer()

    observer.schedule(
        SecurityMonitor(),
        MONITOR_FOLDER,
        recursive=True
    )

    observer.start()

    print("[SUCCESS] SHA-256 real-time monitoring started!")
    print("[SUCCESS] Security logging enabled.")
    print("Press CTRL + C to stop.")

    try:
        while True:
            time.sleep(1)

    except KeyboardInterrupt:
        observer.stop()

    observer.join()
    print("[STOPPED] Monitoring stopped.")
