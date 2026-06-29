class Conversation:
    def __init__(self, max_history=10):
        self.max_history = max_history
        self.messages = []

    def add(self, role: str, content: str):
        self.messages.append({
            "role": role,
            "content": content
        })

        # نگه داشتن فقط آخرین پیام‌ها
        if len(self.messages) > self.max_history:
            self.messages.pop(0)

    def get(self):
        return self.messages

    def clear(self):
        self.messages = []
