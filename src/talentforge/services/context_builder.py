class ContextBuilder:

    def __init__(self, memory):
        self.memory = memory

    def build(self, question):

        history = self.memory.short.recent_history()

        docs = self.memory.search(question)

        context = []

        context.append("Conversation:")

        for msg in history:
            context.append(
                f"{msg.role}: {msg.content}"
            )

        context.append("\nKnowledge:")

        context.extend(docs)

        return "\n".join(context)