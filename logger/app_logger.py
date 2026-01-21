import json
from datetime import datetime

def log_event(data):
    data["timestamp"] = datetime.utcnow().isoformat()
    with open("logs/application.log", "a") as f:
        f.write(json.dumps(data) + "\n")
