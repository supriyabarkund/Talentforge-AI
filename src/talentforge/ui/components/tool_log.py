"""
Tool execution log — scrollable log of all tool invocations.
"""

import json

import streamlit as st
from datetime import datetime


TOOL_COLORS = {
    "employee": "tool-employee",
    "leave": "tool-leave",
    "policy": "tool-policy",
    "calculator": "tool-calculator",
    "email": "tool-email",
    "resume": "tool-resume",
    "pdf": "tool-pdf",
}


def _init_tool_log_state():
    """Initialize tool log session state."""
    if "tool_log" not in st.session_state:
        st.session_state.tool_log = []


def add_tool_log_entry(
    tool_name: str,
    action: str,
    parameters: dict,
    result: str,
):
    """Add a new tool execution entry to the log."""
    _init_tool_log_state()

    st.session_state.tool_log.append(
        {
            "timestamp": datetime.now(),
            "tool_name": tool_name,
            "action": action,
            "parameters": parameters,
            "result": str(result)[:500],  # truncate for display
            "result_full": str(result),
        }
    )


def render_tool_log():
    """Render the tool execution log panel."""
    _init_tool_log_state()

    entries = st.session_state.tool_log

    # ── Header with count and clear ──
    col_title, col_count, col_clear = st.columns([5, 2, 1])
    with col_title:
        st.markdown("#### 🔧 Tool Execution Log")
    with col_count:
        if entries:
            st.markdown(
                f'<span class="badge badge-cyan" style="margin-top: 0.6rem; display: inline-block;">'
                f"{len(entries)} executions</span>",
                unsafe_allow_html=True,
            )
    with col_clear:
        if st.button("🗑️", key="clear_tool_log", help="Clear tool logs"):
            st.session_state.tool_log = []
            st.rerun()

    if not entries:
        st.markdown(
            """
            <div class="empty-state" style="padding: 1.5rem;">
                <div class="empty-icon">🔧</div>
                <p>No tool executions yet</p>
                <p style="font-size: 0.72rem; margin-top: 0.3rem;">
                    Tool invocations will appear here as the AI processes your requests
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )
        return

    # ── Render entries (most recent first) ──
    for i, entry in enumerate(reversed(entries)):
        tool = entry["tool_name"]
        action = entry["action"]
        params = entry["parameters"]
        result = entry["result"]
        timestamp = entry["timestamp"]
        tool_class = TOOL_COLORS.get(tool.lower(), "")

        time_str = (
            timestamp.strftime("%I:%M:%S %p")
            if isinstance(timestamp, datetime)
            else str(timestamp)
        )

        # Truncated params display
        params_preview = json.dumps(params, default=str)
        if len(params_preview) > 80:
            params_preview = params_preview[:80] + "..."

        st.markdown(
            f"""
            <div class="tool-log-entry {tool_class}">
                <div style="display: flex; justify-content: space-between; align-items: center;">
                    <div>
                        <span class="tool-name">{tool}</span>
                        <span style="color: var(--text-muted); margin: 0 4px;">→</span>
                        <span class="tool-action">{action}</span>
                    </div>
                    <span class="tool-time">{time_str}</span>
                </div>
                <div style="color: var(--text-secondary); font-size: 0.75rem; margin-top: 4px;">
                    Params: <code style="color: var(--text-muted);">{params_preview}</code>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        with st.expander(f"📋 Details — {tool}.{action}", expanded=False):
            st.markdown("**Parameters:**")
            st.json(params)
            st.markdown("**Result:**")
            st.code(entry.get("result_full", result), language="text")
