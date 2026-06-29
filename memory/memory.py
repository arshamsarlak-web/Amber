import json
import os


class Memory:
    def __init__(self, path="memory/history.json"):
        self.path = path
        self.data = self.load()

    def load(self):
        if not os.path.exists(self.path):
            return []
        try:
            with open(self.path, "r") as f:
                return json.load(f)
        except:
            return []

    def save(self):
        with open(self.path, "w") as f:
            json.dump(self.data, f, indent=2)

    def add(self, role, content):
        self.data.append({
            "role": role,
            "content": content
        })
        self.save()

    def get_all(self):
        return self.data

    def clear(self):
        self.data = []
        self.save()
