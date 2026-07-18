from .short_term_memory import ShortTermMemory
from .long_term_memory import LongTermMemory


class MemoryManager:

    def __init__(self):
        self.short_memory = ShortTermMemory()
        self.long_memory = LongTermMemory()

    def remember_chat(self, user, assistant) -> None:

        self.short_memory.add_user_message(user)
        self.short_memory.add_assistant_message(assistant)

        self.long_memory.add_document(
            doc_id=f"chat-{len(self.short_memory.history())}",
            text=f"User: {user}\nAssistant:{assistant}",
            metadata={"type": "chat"},
        )

    def remember_policy(
        self, doc_id: str, text: str, policy_name: str, source: str, chunk: int
    ) -> None:

        self.long_memory.add_document(
            doc_id=doc_id,
            text=text,
            metadata={
                "type": "policy",
                "policy_name": policy_name,
                "file": source,
                "chunk": chunk,
            },
        )

    def remember_resume(self, employee: str, text: str) -> None:

        self.long_memory.add_document(employee, text, {"type": "resume"})

    def search(self, question: str) -> str:

        return self.long_memory.search(question)

    def search_policies(self, question: str, limit: int = 3):

        return self.long_memory.search(
            query=question, document_type="policy", limit=limit
        )

    def search_resumes(self, question: str, limit: int = 3):

        return self.long_memory.search(
            query=question, document_type="resume", limit=limit
        )

    def search_chats(self, question: str, limit: int = 3):

        return self.long_memory.search(
            query=question, document_type="chat", limit=limit
        )

    def retrieve(self, query: str) -> str:

        short = self.short_memory.retrieve()

        long = self.long_memory.search(query)

        return f"""
                    Recent Conversation

                    {short}

                    Relevant History

                    {long}
                """

    def store(
        self,
        question: str,
        answer: str,
    ) -> None:

        self.short_memory.add_user_message(question)
        self.short_memory.add_assistant_message(answer)

        self.long_memory.add_document(
            doc_id=f"chat-{len(self.short_memory.history())}",
            text=f"User: {question}\nAssistant: {answer}",
            metadata={"type": "chat"},
        )

    def list_policies(self):

        return self.long_memory.list_policies()

    def delete_policy(self, filename: str):

        return self.long_memory.delete_policy(filename)
    
    def delete_all_policies(self):

        return self.long_memory.delete_all_policies()