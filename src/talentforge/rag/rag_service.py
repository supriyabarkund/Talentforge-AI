from talentforge.llm.llm_service import LLMService
from talentforge.rag.policy_retriever import PolicyRetriever
from talentforge.memory.memory_manager import MemoryManager


class RAGService:

    def __init__(self):
        memory = MemoryManager()
        self.retriever = PolicyRetriever(memory)
        self.llm = LLMService().get_llm()

    def retrieve_context(self, question: str) -> str:

        return self.retriever.retrieve_context(question)

    def answer(self, question: str) -> str:

        context = self.retrieve_context(question)

        if not context:
            return "I could not find this information in the HR policies."

        return self.llm.answer(query=question, tool_result=context)
