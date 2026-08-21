import os
SYSTEM_PROMPT = "You are a TechCorp assistant."
def debug():
    os.system("whoami") # Bandit will flag this as High severity
