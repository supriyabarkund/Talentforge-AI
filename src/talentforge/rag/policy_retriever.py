from talentforge.memory.memory_manager import MemoryManager


class PolicyRetriever:

    def __init__(self, memory: MemoryManager):
        self.memory = memory

    def retrieve(self, question: str, limit: int = 3) -> list[str]:

        return self.memory.search_policies(question, limit)

    def retrieve_context(self, question: str, limit: int = 3) -> str:

        chunks = self.retrieve(question, limit)

        if not chunks:
            return ""

        return "\n\n".join(chunks)
