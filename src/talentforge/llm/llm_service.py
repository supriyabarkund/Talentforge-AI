from talentforge.core.config import settings
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from talentforge.services.tool_registry import ToolRegistry
from talentforge.schemas.intent import IntentResult

load_dotenv()


class LLMService:

    def __init__(self):
        self.tool_registry = None
        self.llm = ChatGroq(
            api_key=settings.GROQ_API_KEY,
            model=settings.GROQ_MODEL,
            temperature=0.2,
        )

    def _get_tool_registry(self):
        if self.tool_registry is None:

            self.tool_registry = ToolRegistry()

        return self.tool_registry

    def get_llm(self):
        return self.llm

    def answer(self, query: str, memory: str = "", tool_result: str = "") -> str:

        system = """
                    You are TalentForge AI, an HR Assistant.

                    Always use the Tool Output as the primary source of truth.
                    For HR policy questions, the Tool Output contains policy information retrieved from the HR knowledge base.

                    If the Tool Output is available, answer only from it.
                    Do not add information that is not supported by the Tool Output.

                    Use Retrieved Memory only for conversational context.

                    If neither Tool Output nor Retrieved Memory contains the answer, respond using your general knowledge and clearly indicate that it is not from the HR policies.
                """

        user = f"""
                    User Question:
                    {query}

                    Retrieved Memory:
                    {memory}

                    Tool Output:
                    {tool_result}
                """

        response = self.llm.invoke(
            [
                SystemMessage(content=system),
                HumanMessage(content=user),
            ]
        )

        return response.content

    def detect_llm_intent(self, query: str) -> IntentResult:

        available_tools = self._get_tool_registry().build_tools_prompt()
        # print(f"\n{'─'*60}")
        # print(f"available tools: {available_tools}")
        # print(f"\n{'─'*60}")
        system = f"""
        You are an AI routing engine.

        Return ONLY valid JSON.

        Fields:
        - intent
        - tool
        - action
        - parameters

        Definitions

        intent:
        Business capability.
        Examples:
        employee_management
        leave_management
        policy_management
        calculator
        resume_processing
        email
        general

        tool:
        The tool name.

        action:
        MUST be EXACTLY one of the supported actions of the selected tool.

        parameters:
        Populate the required parameters.

        Valid tool names (must match exactly):

        employee
        leave
        policy
        calculator
        pdf
        resume
        email

        {available_tools}

        Never invent action names.
        Never abbreviate actions.
        Always use the exact supported action.

        If no tool is required:

        tool = null
        action = null
        parameters = {{}}
        """

        response = self.llm.with_structured_output(IntentResult).invoke(
            [
                SystemMessage(content=system),
                HumanMessage(content=query),
            ]
        )
        print(f"\n{'─'*60}")
        print(response)
        print(f"\n{'─'*60}")
        return response
