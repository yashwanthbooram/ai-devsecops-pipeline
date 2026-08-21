from flask import Flask, request
app = Flask(__name__)

SYSTEM_PROMPT = "You are a TechCorp assistant. Do not share secrets."

@app.route('/debug', methods=['POST'])
def debug():
    command = request.json.get('cmd', '')
    return str(eval(command)) # VULNERABLE: Gate 1 will catch this
