"""
LangSmith trace panel — links and tracing status.
"""

import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()


def render_trace_panel():
    """Render the LangSmith trace link panel."""

    tracing_enabled = os.getenv("LANGCHAIN_TRACING_V2", "false").lower() == "true"
    langsmith_project = os.getenv("LANGSMITH_PROJECT") or os.getenv("LANGCHAIN_PROJECT", "default")
    langsmith_api_key = os.getenv("LANGSMITH_API_KEY", "")
    langsmith_endpoint = os.getenv("LANGSMITH_ENDPOINT", "https://api.smith.langchain.com")

    # Has key set?
    has_key = bool(langsmith_api_key) and langsmith_api_key != "xxxxxxxx"

    st.markdown(
        """
        <div class="glass-card">
            <h4>🔗 LangSmith Tracing</h4>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Status indicators ──
    if tracing_enabled and has_key:
        status_html = """
        <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 0.75rem;">
            <span class="status-dot active"></span>
            <span style="color: var(--accent-emerald); font-size: 0.82rem; font-weight: 500;">
                Tracing Active
            </span>
        </div>
        """
    elif tracing_enabled and not has_key:
        status_html = """
        <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 0.75rem;">
            <span class="status-dot" style="background: var(--accent-amber);"></span>
            <span style="color: var(--accent-amber); font-size: 0.82rem; font-weight: 500;">
                Tracing Enabled (No API Key)
            </span>
        </div>
        """
    else:
        status_html = """
        <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 0.75rem;">
            <span class="status-dot idle"></span>
            <span style="color: var(--text-muted); font-size: 0.82rem; font-weight: 500;">
                Tracing Disabled
            </span>
        </div>
        """

    st.markdown(status_html, unsafe_allow_html=True)

    # ── Project info ──
    st.markdown(
        f"""
        <div style="font-size: 0.78rem; margin-bottom: 0.5rem;">
            <span style="color: var(--text-secondary);">Project:</span>
            <span style="color: var(--accent-violet-light); font-weight: 500;">
                {langsmith_project}
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # ── Trace link ──
    dashboard_url = "https://smith.langchain.com"

    st.markdown(
        f"""
        <a href="{dashboard_url}" target="_blank" class="trace-link">
            🔍 Open LangSmith Dashboard
        </a>
        """,
        unsafe_allow_html=True,
    )

    # ── Config details (collapsible) ──
    with st.expander("⚙️ Tracing Config", expanded=False):
        config_items = {
            "LANGCHAIN_TRACING_V2": str(tracing_enabled),
            "LANGSMITH_PROJECT": langsmith_project,
            "LANGSMITH_ENDPOINT": langsmith_endpoint,
            "API Key": "✅ Configured" if has_key else "❌ Not set",
        }
        for key, val in config_items.items():
            st.markdown(
                f'<div style="font-size: 0.75rem; padding: 2px 0;">'
                f'<span style="color: var(--text-muted);">{key}:</span> '
                f'<span style="color: var(--text-primary);">{val}</span></div>',
                unsafe_allow_html=True,
            )
