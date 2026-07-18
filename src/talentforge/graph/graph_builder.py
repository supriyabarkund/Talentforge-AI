from langgraph.graph import END, StateGraph
from talentforge.graph.nodes import (
    classify_request,
    retrieve_memory,
    execute_tool,
    generate_response,
    store_memory,
)
from talentforge.graph.router import need_tool
from talentforge.schemas.state import HRAgentState


class GraphBuilder:

    def __init__(self):
        self.graph = self._build_graph()

    def _build_graph(self):

        builder = StateGraph(HRAgentState)

        builder.add_node("classify_request", classify_request)
        builder.add_node("retrieve_memory", retrieve_memory)
        builder.add_node("execute_tool", execute_tool)
        builder.add_node("generate_response", generate_response)
        builder.add_node("store_memory", store_memory)

        builder.set_entry_point("classify_request")
        builder.add_edge("classify_request", "retrieve_memory")
        builder.add_conditional_edges(
            "retrieve_memory",
            need_tool,
            {
                "execute_tool": "execute_tool",
                "generate_response": "generate_response",
            },
        )
        builder.add_edge("execute_tool", "generate_response")
        builder.add_edge("generate_response", "store_memory")
        builder.add_edge("store_memory", END)

        return builder.compile()

    def get_graph(self):
        return self.graph
