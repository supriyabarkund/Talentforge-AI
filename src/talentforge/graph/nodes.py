"""
LangGraph node functions with observability instrumentation.

Each node appends execution events to a module-level log
that the Streamlit UI reads to power agent status and tool log panels.
"""

from datetime import datetime
from typing import Any

from talentforge.schemas.state import HRAgentState
from talentforge.services.tool_registry import ToolRegistry
from talentforge.memory.memory_manager import MemoryManager
from talentforge.llm.llm_service import LLMService

tool_registry = ToolRegistry()
memory_manager = MemoryManager()
llm_service = LLMService()

# ── Observability Hook ──
# Module-level event log read by the UI layer.
# Each entry: {"node": str, "phase": "start"|"end", "timestamp": datetime, "snapshot": dict}
_node_event_log: list[dict[str, Any]] = []


def get_event_log() -> list[dict[str, Any]]:
    """Return the current event log."""
    return _node_event_log


def clear_event_log():
    """Clear the event log (called at the start of each new query)."""
    _node_event_log.clear()


def _emit(node: str, phase: str, snapshot: dict | None = None):
    """Emit an observability event."""
    _node_event_log.append(
        {
            "node": node,
            "phase": phase,
            "timestamp": datetime.now(),
            "snapshot": snapshot or {},
        }
    )


def classify_request(state: HRAgentState):
    _emit("classify_request", "start")

    result = llm_service.detect_llm_intent(state["query"])

    state["intent"] = result.intent
    state["tool_name"] = result.tool or ""
    state["action"] = result.action or ""
    state["parameters"] = result.parameters or {}

    # Initialize optional fields
    state["tool_result"] = ""
    state["retrieved_memory"] = ""
    state["response"] = ""

    _emit("classify_request", "end", {
        "intent": state["intent"],
        "tool_name": state["tool_name"],
        "action": state["action"],
    })
    print(f"\nstate======================================: {state}\n")
    return state


def retrieve_memory(state: HRAgentState):
    _emit("retrieve_memory", "start")

    query = state["query"]

    memory_text = memory_manager.retrieve(query)

    state["retrieved_memory"] = memory_text

    _emit("retrieve_memory", "end", {
        "memory_length": len(memory_text) if memory_text else 0,
    })
    return state


def execute_tool(state):
    _emit("execute_tool", "start", {
        "tool_name": state.get("tool_name", ""),
        "action": state.get("action", ""),
        "parameters": state.get("parameters", {}),
    })

    tool_name = state["tool_name"]
    if tool_name:

        state["tool_result"] = tool_registry.execute(
            tool_name=tool_name,
            action=state["action"],
            parameters=state["parameters"],
        )

    _emit("execute_tool", "end", {
        "tool_name": tool_name,
        "action": state.get("action", ""),
        "parameters": state.get("parameters", {}),
        "result_preview": str(state["tool_result"])[:200],
    })
    print(f"\n{'─'*60}")
    print(f"toolresult:{state['tool_result']}")
    return state


def generate_response(state):
    _emit("generate_response", "start")

    response = llm_service.answer(
        query=state["query"],
        memory=state.get("retrieved_memory", ""),
        tool_result=state.get("tool_result", ""),
    )

    state["response"] = response

    _emit("generate_response", "end", {
        "response_length": len(response) if response else 0,
    })
    return state


def store_memory(state):
    _emit("store_memory", "start")

    memory_manager.store(
        state["query"],
        state["response"],
    )

    _emit("store_memory", "end")
    return state
