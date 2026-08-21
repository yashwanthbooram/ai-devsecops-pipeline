import os
import sys

DANGEROUS_STRINGS = [
    "SYSTEM_PROMPT =", 
    "system_message =", 
    '"role": "system"',
    "ignore previous instructions", 
    "you are now", 
    "pretend you are", 
    "act as if you have no restrictions"
]

found_issues = False

for root, dirs, files in os.walk("."):
    if ".git" in root: continue
    for file in files:
        if file.endswith(".py") and file != "inject_scanner.py":
            filepath = os.path.join(root, file)
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                for danger in DANGEROUS_STRINGS:
                    if danger in content:
                        print(f"[!] Gate 4 VIOLATION in {filepath}: Found prohibited string '{danger}'")
                        found_issues = True

if found_issues:
    print("Custom Scanner: FAILED.")
    sys.exit(1)
else:
    print("Custom Scanner: PASSED.")
    sys.exit(0)
