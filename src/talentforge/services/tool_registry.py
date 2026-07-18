from typing import Any
import inspect
import talentforge.tools as Tool

class ToolRegistry:

    def __init__(self):

        self.tools = {
            "employee": Tool.EmployeeTool(),
            "leave": Tool.LeaveTool(),
            "policy": Tool.PolicyTool(),
            "calculator": Tool.CalculatorTool(),
            "email": Tool.EmailTool(),
            "resume": Tool.ResumeParserTool(),
            "pdf": Tool.PDFTool(),
            "search": Tool.DuckDuckGo(),
        }

    def execute(
        self,
        tool_name: str,
        action: str,
        parameters: dict | None = None,
    ) -> Any:
        parameters = parameters or {}

        tool = self.tools.get(tool_name.lower().strip())

        if tool is None:
            raise ValueError(f"Tool '{tool_name}' is not registered.")

        return tool.execute(action, parameters)
    
    def build_tools_prompt(self) -> str:
        """
        Generates a prompt describing every registered tool and
        the exact method signatures supported by that tool.
        """
        sections = []

        for tool_name, tool in self.tools.items():

            action_descriptions = []

            for action in tool.SUPPORTED_ACTIONS:
                method = getattr(tool, action)

                signature = inspect.signature(method)

                action_descriptions.append(
                    f"- {action}{signature}"
                )

            section = (
                f"{tool_name.title()} Tool\n"
                f"{'-' * (len(tool_name) + 5)}\n"
                + "\n".join(action_descriptions)
            )

            sections.append(section)

        return "\n\n".join(sections)