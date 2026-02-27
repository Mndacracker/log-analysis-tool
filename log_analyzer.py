import re

LOG_FILE = "sample.log"

suspicious_patterns = [
    r"Failed password",
    r"Invalid user",
    r"authentication failure",
    r"sudo: .*incorrect password",
]

def analyze_log(file_path):
    print("=== Suspicious Activity Report ===\n")
    with open(file_path, "r") as file:
        for line_number, line in enumerate(file, 1):
            for pattern in suspicious_patterns:
                if re.search(pattern, line, re.IGNORECASE):
                    print(f"[ALERT] Line {line_number}: {line.strip()}")

if __name__ == "__main__":
    analyze_log(LOG_FILE)
