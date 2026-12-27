
# File Integrity Monitor (FIM)

A Python-based cybersecurity project that monitors files and detects unauthorized changes using SHA-256 cryptographic hashing.

## Project Overview

File Integrity Monitor (FIM) is a security tool designed to monitor files and identify changes such as modification or deletion.

It generates cryptographic hashes of files and compares them against previously stored baseline hashes to detect changes.

## Features

- SHA-256 hash generation
- Baseline hash creation and storage
- File modification detection
- File deletion detection
- Monitoring multiple files
- Real-time file monitoring implementation

## Technologies Used

- Python
- hashlib
- JSON
- OS module
- Watchdog

## Project Structure

```text
File-Integrity-Monitor/
│
├── main.py
├── hash_generator.py
├── realtime_monitor.py
├── baseline.json
├── monitored_files/
│   ├── file1.txt
│   ├── file2.txt
│   └── generate_report.py
└── README.md
```

## How It Works

1. The program scans files inside the monitored directory.
2. SHA-256 hashes are generated for the files.
3. The hashes are stored in a baseline JSON file.
4. The program compares current hashes with stored hashes.
5. Changes are reported when file integrity is affected.

## How to Run

Clone the repository:

```bash
git clone https://github.com/skmohammedafzal/File-Integrity-Monitor.git
```

Navigate to the project folder:

```bash
cd File-Integrity-Monitor
```

Run the main program:

```bash
python main.py
```

## Learning Outcomes

- Understanding cryptographic hashing
- Learning file integrity verification
- Understanding basic cybersecurity monitoring
- Working with Python file handling and JSON

## Author

Sk Mohammed Afzal

GitHub: https://github.com/skmohammedafzal
## Project Demonstration

### File Modification Detection
![Modification Detection](screenshots/modification.png)

### New File Detection
![New File Detection](screenshots/new-file.png)

### Real-Time Monitoring
![Real-Time Monitoring](screenshots/realtime-monitor.png)
