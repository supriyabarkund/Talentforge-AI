"""
Agent status indicator — shows which graph node is currently active.
"""

import streamlit as st


GRAPH_NODES = [
    ("classify_request", "🏷️ Classify"),
    ("retrieve_memory", "🧠 Memory"),
    ("execute_tool", "🔧 Tool"),
    ("generate_response", "💬 Generate"),
    ("store_memory", "💾 Store"),
]


def _init_agent_state():
    """Initialize agent-related session state."""
    if "current_agent" not in st.session_state:
        st.session_state.current_agent = None
    if "workflow_steps" not in st.session_state:
        st.session_state.workflow_steps = []
    if "last_intent" not in st.session_state:
        st.session_state.last_intent = None
    if "last_tool_name" not in st.session_state:
        st.session_state.last_tool_name = None
    if "last_engine" not in st.session_state:
        st.session_state.last_engine = None


def render_agent_status():
    """Render the agent status bar showing workflow progress."""
    _init_agent_state()

    current = st.session_state.current_agent
    completed = set(st.session_state.workflow_steps)
    intent = st.session_state.last_intent
    tool_name = st.session_state.last_tool_name
    engine = st.session_state.last_engine

    # ── Status overview ──
    if current:
        status_dot = "processing"
        status_text = f"Processing: {current}"
        status_color = "var(--accent-amber)"
    elif completed:
        status_dot = "complete"
        status_text = "✅ Complete"
        status_color = "var(--accent-emerald)"
    else:
        status_dot = "idle"
        status_text = "Idle — waiting for input"
        status_color = "var(--text-muted)"

    st.markdown(
        f"""
        <div class="agent-status-bar">
            <span class="status-dot {status_dot}"></span>
            <span style="color: {status_color}; font-weight: 500; font-size: 0.85rem;">
                {status_text}
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Engine badge ──
    if engine:
        engine_label = "🌐 LangGraph" if engine == "graph" else "🚀 CrewAI"
        engine_badge = "badge-violet" if engine == "graph" else "badge-cyan"
        detail_parts = [f'<span class="badge {engine_badge}">{engine_label}</span>']
        if intent:
            detail_parts.append(
                f'<span class="badge badge-amber">Intent: {intent}</span>'
            )
        if tool_name:
            detail_parts.append(
                f'<span class="badge badge-emerald">Tool: {tool_name}</span>'
            )

        st.markdown(
            f"""
            <div style="display: flex; gap: 8px; flex-wrap: wrap; margin-bottom: 0.75rem;">
                {"&nbsp;".join(detail_parts)}
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── Node progress pills ──
    if completed or current:
        pills = []
        for node_id, label in GRAPH_NODES:
            if node_id == current:
                cls = "active"
                dot = "🟡"
            elif node_id in completed:
                cls = "complete"
                dot = "🟢"
            else:
                cls = "pending"
                dot = "⚪"

            pills.append(
                f'<span class="wf-node {cls}">{dot} {label}</span>'
            )

        # Arrows between pills
        arrows = ' <span style="color: var(--text-muted); font-size: 0.7rem;">→</span> '.join(
            pills
        )
        st.markdown(
            f'<div style="margin-bottom: 0.75rem;">{arrows}</div>',
            unsafe_allow_html=True,
        )
