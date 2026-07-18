from dataclasses import dataclass, field
from typing import List

@dataclass
class ConversationMessage:
    role: str
    content: str

@dataclass
class ConversationMemory:
    employee_id: str | None = None
    current_task: str | None = None
    history: List[ConversationMessage] = field(default_factory=list)

    def add(self, role: str, message: str):
        self.history.append(
            ConversationMessage(role, message)
        )

    def last_messages(self, limit=5):
        return self.history[-limit:]