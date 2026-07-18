from crewai.tools import BaseTool

from talentforge.tools.policy_tool import PolicyTool

class PolicyCrewTool(BaseTool):
    name: str = "Policy Search"

    description: str = (
        "Search HR policies by title, category, keyword, or policy ID."
    )

    def _run(self, query: str) -> str:

        service = PolicyTool()

        # Search by policy ID
        policy = service.get_policy_by_id(query.upper())
        if policy:
            return self._format_policy(policy)

        # Search by title
        policy = service.get_policy_by_title(query)
        if policy:
            return self._format_policy(policy)

        # Search by category
        policies = service.get_policies_by_category(query)
        if policies:
            return "\n\n".join(
                self._format_policy(policy) for policy in policies
            )

        # Keyword search
        policies = service.search_policy(query)
        if policies:
            return "\n\n".join(
                self._format_policy(policy) for policy in policies
            )

        return f"No policy found for '{query}'."

    def _format_policy(self, policy) -> str:
        if not policy:
            return "no policy found"
        return (
            f"Policy ID: {policy.policy_id}\n"
            f"Title: {policy.title}\n"
            f"Category: {policy.category}\n"
            f"Description: {policy.description}"
        )