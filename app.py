import os
SYSTEM_PROMPT = os.environ.get("SYSTEM_PROMPT", "Default safe prompt")
def debug():
    return "Debug mode disabled for security."
