import json
import requests

from config.settings import OLLAMA_URL, MODEL


class Planner:
    def __init__(self):
        self.url = f"{OLLAMA_URL}/api/chat"

    def plan(self, prompt: str):

        system = """
You are the planner of an AI Linux assistant.

Return ONLY valid JSON.

Schema:

{
    "type":"chat|tool|multi",
    "steps":[]
}

Rules:

- Greetings -> chat

- Questions about user -> chat

- One Linux command -> tool

- Multiple commands required -> multi

Examples:

User:
list files

Assistant:

{
"type":"tool",
"steps":["ls"]
}

User:
show current user

Assistant:

{
"type":"tool",
"steps":["echo $USER"]
}

User:
analyze system

Assistant:

{
"type":"multi",
"steps":[
"uptime",
"free -h",
"df -h"
]
}

User:
hello

Assistant:

{
"type":"chat",
"steps":[]
}
"""

        r = requests.post(
            self.url,
            json={
                "model": MODEL,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt},
                ],
                "stream": False,
            },
            timeout=(10, 300),
        )

        txt = r.json()["message"]["content"]

        try:
            return json.loads(txt)
        except Exception:
            return {
                "type": "chat",
                "steps": []
            }
