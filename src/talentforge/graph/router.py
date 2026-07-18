from talentforge.schemas.state import HRAgentState


def need_tool(state: HRAgentState):

    if state.get("action"):
        return "execute_tool"

    return "generate_response"
