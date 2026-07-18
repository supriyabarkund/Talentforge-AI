from .models import ConversationMemory

class ShortTermMemory:

    def __init__(self):
        self.memory = ConversationMemory()

    def set_employee(self, employee_id: str):
        self.memory.employee_id = employee_id

    def employee(self):
        return self.memory.employee_id

    def set_task(self, task: str):
        self.memory.current_task = task

    def task(self):
        return self.memory.current_task

    def add_user_message(self, text: str):
        self.memory.add("user", text)

    def add_assistant_message(self, text: str):
        self.memory.add("assistant", text)

    def history(self):
        return self.memory.history

    def recent_history(self):
        return self.memory.last_messages()
    
    def retrieve(self) -> str:
        messages = self.recent_history()

        if not messages:
            return "No recent conversation."

        return "\n".join(
            f"{msg.role}: {msg.content}"
            for msg in messages
        )