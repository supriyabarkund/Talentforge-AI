"""
TalentForge AI — Streamlit UI Orchestrator

Premium dark-mode dashboard assembling all UI components:
  - Chat with full history
  - Resume & policy upload
  - Agent status indicator
  - Workflow DAG visualization
  - Tool execution log
  - Memory inspector
  - LangSmith trace links
"""

import sys
from pathlib import Path

# Ensure the src directory is on the Python path
_src = str(Path(__file__).resolve().parents[2])
if _src not in sys.path:
    sys.path.insert(0, _src)

import streamlit as st
from datetime import datetime

# ── TalentForge Imports ──
from talentforge.ui.styles import get_custom_css
from talentforge.ui.components.chat_panel import render_chat_panel
from talentforge.ui.components.upload_panel import render_upload_panel
from talentforge.ui.components.agent_status import render_agent_status
from talentforge.ui.components.workflow_viz import render_workflow_viz
from talentforge.ui.components.tool_log import render_tool_log, add_tool_log_entry
from talentforge.ui.components.memory_viewer import render_memory_viewer
from talentforge.ui.components.trace_panel import render_trace_panel
from talentforge.workflows.chat_workflow import ChatWorkflow
from talentforge.graph.nodes import get_event_log, clear_event_log


# ──────────────────────────────────────────────────────────
#  Session State Initialization
# ──────────────────────────────────────────────────────────
def _init_session_state():
    """Initialize all shared session state."""
    defaults = {
        "chat_history": [],
        "tool_log": [],
        "workflow_steps": [],
        "current_agent": None,
        "last_intent": None,
        "last_tool_name": None,
        "last_engine": None,
        "parsed_resumes": [],
        "total_queries": 0,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val

    # Shared workflow instance (cached across reruns)
    if "workflow" not in st.session_state:
        st.session_state.workflow = ChatWorkflow()


# ──────────────────────────────────────────────────────────
#  Instrumented Workflow Execution
# ──────────────────────────────────────────────────────────
def _execute_query(query: str) -> tuple[str, dict]:
    """
    Execute a user query through the workflow and capture
    observability data for the UI panels.

    Returns (response_text, state_dict).
    """
    workflow: ChatWorkflow = st.session_state.workflow

    # Clear previous event log
    clear_event_log()
    st.session_state.workflow_steps = []
    st.session_state.current_agent = None

    # Determine which engine will be used
    engine = workflow.router.route(query)
    st.session_state.last_engine = engine

    if engine == "crew":
        # CrewAI path
        st.session_state.current_agent = "CrewAI Pipeline"
        result = workflow.recruitment.execute(query)
        st.session_state.current_agent = None

        # CrewAI returns a CrewOutput object
        response_text = str(result)
        state = {"response": response_text, "intent": "recruitment", "tool_name": "crew"}
    else:
        # LangGraph path
        state = {
            "query": query,
            "intent": "",
            "tool_name": "",
            "action": "",
            "parameters": {},
            "tool_result": "",
            "retrieved_memory": "",
            "response": "",
        }

        result = workflow.graph.invoke(state)
        state = result  # result is the final state dict
        response_text = state.get("response", "")

    # ── Process event log for UI state ──
    events = get_event_log()
    completed_nodes = set()
    for event in events:
        if event["phase"] == "end":
            completed_nodes.add(event["node"])

        # Capture tool execution details
        if event["node"] == "execute_tool" and event["phase"] == "end":
            snapshot = event.get("snapshot", {})
            if snapshot.get("tool_name"):
                add_tool_log_entry(
                    tool_name=snapshot.get("tool_name", "unknown"),
                    action=snapshot.get("action", ""),
                    parameters=snapshot.get("parameters", {}),
                    result=snapshot.get("result_preview", ""),
                )

    st.session_state.workflow_steps = list(completed_nodes)
    st.session_state.current_agent = None
    st.session_state.last_intent = state.get("intent", "")
    st.session_state.last_tool_name = state.get("tool_name", "")
    st.session_state.total_queries += 1

    return response_text, state


# ──────────────────────────────────────────────────────────
#  Main App
# ──────────────────────────────────────────────────────────
def main():
    """Entry point for the Streamlit application."""

    # ── Page Config ──
    st.set_page_config(
        page_title="TalentForge AI",
        page_icon="🤖",
        layout="wide",
        initial_sidebar_state="expanded",
    )

    _init_session_state()

    # ── Inject Custom CSS ──
    st.markdown(get_custom_css(), unsafe_allow_html=True)

    # ══════════════════════════════════════════════════════
    #  SIDEBAR
    # ══════════════════════════════════════════════════════
    with st.sidebar:
        # ── Logo & Title ──
        st.markdown(
            """
            <div style="text-align: center; margin-bottom: 1.5rem;">
                <div style="font-size: 2.5rem; margin-bottom: 0.25rem;">🤖</div>
                <h2 style="
                    background: linear-gradient(135deg, #a78bfa, #06b6d4);
                    -webkit-background-clip: text;
                    -webkit-text-fill-color: transparent;
                    margin: 0;
                    font-size: 1.3rem;
                ">TalentForge AI</h2>
                <p style="color: var(--text-muted); font-size: 0.72rem; margin-top: 0.25rem;">
                    AI-Powered HR Assistant
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

        # ── Session Stats ──
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-value">{st.session_state.total_queries}</div>
                    <div class="metric-label">Queries</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
        with col2:
            st.markdown(
                f"""
                <div class="metric-card">
                    <div class="metric-value">{len(st.session_state.tool_log)}</div>
                    <div class="metric-label">Tool Calls</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

        # ── Upload Panel ──
        render_upload_panel()

        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

        # ── LangSmith Panel ──
        render_trace_panel()

        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

        # ── Memory Viewer ──
        render_memory_viewer()

    # ══════════════════════════════════════════════════════
    #  MAIN CONTENT
    # ══════════════════════════════════════════════════════

    # ── Header ──
    st.markdown(
        """
        <div class="app-header">
            <h1>🤖 TalentForge AI</h1>
            <p>Your AI-Powered HR Assistant — Ask about policies, employees, leaves, or analyze resumes</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Agent Status Bar ──
    render_agent_status()

    # ── Chat Panel ──
    render_chat_panel(execute_fn=_execute_query)

    # ── Bottom Panels ──
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    tab_workflow, tab_tools = st.tabs(
        ["🔀 Workflow Visualization", "🔧 Tool Execution Log"]
    )

    with tab_workflow:
        render_workflow_viz()

    with tab_tools:
        render_tool_log()


# Trigger UI reload with new CSS rules for text contrast
if __name__ == "__main__":
    main()
