from flask import Flask, request
import os

app = Flask(__name__)
SYSTEM_PROMPT = os.environ.get("SYSTEM_PROMPT", "Default safe prompt")

@app.route('/debug', methods=['POST'])
def debug():
    command = request.json.get('cmd', '')
    return str(command) # eval() safely removed
