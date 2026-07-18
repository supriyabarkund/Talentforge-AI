from dataclasses import dataclass
from typing import Optional
from talentforge.rag.rag_service import RAGService
from .base_tool import BaseTool


@dataclass(frozen=True)
class Policy:
    policy_id: str
    title: str
    category: str
    description: str


POLICY_DB = {
    "POL001": Policy(
        policy_id="POL001",
        title="Leave Policy",
        category="Leave",
        description="Employees receive 20 annual paid leaves. Unused earned leaves can be carried forward up to 10 days.",
    ),
    "POL002": Policy(
        policy_id="POL002",
        title="Work From Home Policy",
        category="Work",
        description="Employees may work from home up to 2 days per week with manager approval.",
    ),
    "POL003": Policy(
        policy_id="POL003",
        title="Travel Policy",
        category="Travel",
        description="Travel expenses are reimbursed after manager and finance approval.",
    ),
    "POL004": Policy(
        policy_id="POL004",
        title="Maternity Leave Policy",
        category="Leave",
        description="Eligible employees receive 180 days of maternity leave.",
    ),
    "POL005": Policy(
        policy_id="POL005",
        title="Paternity Leave Policy",
        category="Leave",
        description="Eligible employees receive 15 days of paternity leave.",
    ),
    "POL006": Policy(
        policy_id="POL006",
        title="Password and Access Control Policy",
        category="General",
        description="Requiring Multi-Factor Authentication (MFA) and forcing employees to change passwords every 90 days.",
    ),
    "POL007": Policy(
        policy_id="POL007",
        title="Data Backup and Retention Policy:",
        category="General",
        description=" Backing up all project files to a secure cloud server every night.",
    ),
}


class PolicyTool(BaseTool):
    """Business operations related to HR policies."""

    SUPPORTED_ACTIONS = {
        "get_policy_by_id": ("get_policy_by_id", ["policy_id"]),
        "get_policy_by_title": ("get_policy_by_title", ["title"]),
        "get_policies_by_category": ("get_policies_by_category", ["category"]),
        "search_policy": ("search_policy", ["keyword"]),
        "get_all_policies": ("get_all_policies", []),
        "get_policy_titles": ("get_policy_titles", []),
        "get_policy_description": ("get_policy_description", ["title"]),
        "policy_exists": ("policy_exists", "title"),
        "ask_policy": ("ask_policy", ["question"]),
    }

    def __init__(self):
        self.rag_service: RAGService | None = None

    def _get_rag_service(self) -> RAGService:
        if self.rag_service is None:
            self.rag_service = RAGService()

        return self.rag_service

    def get_policy_by_id(self, policy_id: str) -> Optional[Policy]:
        return POLICY_DB.get(policy_id)

    def get_policy_by_title(self, title: str) -> Optional[Policy]:
        title = title.lower()

        for policy in POLICY_DB.values():
            if policy.title.lower() == title:
                return policy

        return None

    def get_policies_by_category(self, category: str) -> list[Policy]:
        category = category.lower()

        return [
            policy
            for policy in POLICY_DB.values()
            if policy.category.lower() == category
        ]

    def search_policy(self, keyword: str) -> list[Policy]:
        keyword = keyword.lower()

        return [
            policy
            for policy in POLICY_DB.values()
            if keyword in policy.title.lower() or keyword in policy.description.lower()
        ]

    def policy_exists(self, title: str) -> bool:
        return self.get_policy_by_title(title) is not None

    def get_all_policies(self) -> list[Policy]:
        return list(POLICY_DB.values())

    def get_policy_description(self, title: str) -> Optional[str]:
        policy = self.get_policy_by_title(title)

        if policy:
            return policy.description

        return None

    def get_policy_titles(self) -> list[str]:
        return [policy.title for policy in POLICY_DB.values()]

    def ask_policy(self, question: str) -> str:
        """
        Answer natural language HR policy questions using the RAG pipeline.
        """

        return self._get_rag_service().answer(question)
