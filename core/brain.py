import requests

from config.settings import (
    OLLAMA_URL,
    MODEL,
    SYSTEM_PROMPT
)

from core.planner import Planner
from core.executor import Executor
from core.conversation import Conversation
from memory.memory import Memory


class Brain:

    def __init__(self):

        self.url = f"{OLLAMA_URL}/api/chat"

        self.planner = Planner()
        self.executor = Executor()

        self.memory = Memory()
        self.conversation = Conversation()

        history = self.memory.get_all()

        for item in history:
            self.conversation.add(
                item["role"],
                item["content"]
            )
    def _chat(self, prompt):

        self.conversation.add(
            "user",
            prompt
        )

        response = requests.post(

            self.url,

            json={

                "model": MODEL,

                "messages": [

                    {
                        "role": "system",
                        "content": SYSTEM_PROMPT
                    },

                    *self.conversation.get()

                ],

                "stream": False

            },

            timeout=(10, 300)

        )

        answer = response.json()["message"]["content"]

        self.conversation.add(
            "assistant",
            answer
        )

        self.memory.add(
            "user",
            prompt
        )

        self.memory.add(
            "assistant",
            answer
        )

        return answer
    def ask(self, prompt):

        plan = self.planner.plan(prompt)

        plan_type = plan["type"]

        if plan_type == "chat":
            return self._chat(prompt)

        execution = self.executor.execute(plan)

        command_text = ""

        for item in execution["commands"]:

            command_text += (
                f"Command:\n"
                f"{item['command']}\n\n"
                f"Output:\n"
                f"{item['output']}\n\n"
            )

        response = requests.post(

            self.url,

            json={

                "model": MODEL,

                "messages": [

                    {
                        "role": "system",
                        "content": """
You are Amber-2.

You are explaining the output of Linux commands.

Do NOT invent outputs.

Only explain what the commands returned.

Be concise.
"""
                    },

                    {
                        "role": "user",
                        "content": command_text
                    }

                ],

                "stream": False

            },

            timeout=(10, 300)

        )

        answer = response.json()["message"]["content"]

        return answer
