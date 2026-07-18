"""
Workflow visualization — Mermaid.js DAG of the LangGraph pipeline.
"""

import streamlit as st
import streamlit.components.v1 as components


def _init_workflow_state():
    """Initialize workflow-related session state."""
    if "workflow_steps" not in st.session_state:
        st.session_state.workflow_steps = []
    if "last_engine" not in st.session_state:
        st.session_state.last_engine = None


def _get_node_style(node_id: str, completed: set, current: str | None) -> str:
    """Return Mermaid style class for a node."""
    if node_id == current:
        return "active"
    elif node_id in completed:
        return "complete"
    return "pending"


def render_workflow_viz():
    """Render the workflow DAG visualization using Mermaid."""
    _init_workflow_state()

    completed = set(st.session_state.workflow_steps)
    current = st.session_state.get("current_agent")
    engine = st.session_state.last_engine

    st.markdown(
        """
        <div class="glass-card">
            <h4>🔀 Workflow Pipeline</h4>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if engine == "crew":
        # CrewAI workflow
        _render_crew_workflow(completed)
    else:
        # LangGraph workflow (default)
        _render_graph_workflow(completed, current)


def _render_graph_workflow(completed: set, current: str | None):
    """Render the LangGraph DAG."""

    # Build node styles based on completion
    styles = []
    for node in [
        "classify_request",
        "retrieve_memory",
        "execute_tool",
        "generate_response",
        "store_memory",
    ]:
        s = _get_node_style(node, completed, current)
        if s == "active":
            styles.append(f"style {node} fill:#f59e0b,stroke:#d97706,color:#000")
        elif s == "complete":
            styles.append(f"style {node} fill:#10b981,stroke:#059669,color:#000")
        else:
            styles.append(f"style {node} fill:#1e1e32,stroke:#4a4a6a,color:#94a3b8")

    style_lines = "\n    ".join(styles)

    mermaid_chart = f"""
    <div style="
        background: rgba(15, 15, 26, 0.7);
        border: 1px solid rgba(124, 58, 237, 0.15);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 0.5rem 0;
    ">
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    <script>
        mermaid.initialize({{
            startOnLoad: true,
            theme: 'dark',
            themeVariables: {{
                primaryColor: '#7c3aed',
                primaryTextColor: '#f1f5f9',
                primaryBorderColor: '#5b21b6',
                lineColor: '#64748b',
                secondaryColor: '#1e1e32',
                tertiaryColor: '#0f0f1a',
                fontFamily: 'Inter, sans-serif',
                fontSize: '13px'
            }}
        }});
    </script>
    <div class="mermaid">
    graph LR
        START(("🚀 Start")) --> classify_request["🏷️ Classify<br/>Request"]
        classify_request --> retrieve_memory["🧠 Retrieve<br/>Memory"]
        retrieve_memory -->|"need_tool = true"| execute_tool["🔧 Execute<br/>Tool"]
        retrieve_memory -->|"need_tool = false"| generate_response["💬 Generate<br/>Response"]
        execute_tool --> generate_response
        generate_response --> store_memory["💾 Store<br/>Memory"]
        store_memory --> END(("✅ End"))

        style START fill:#7c3aed,stroke:#5b21b6,color:#fff
        style END fill:#06b6d4,stroke:#0891b2,color:#fff
        {style_lines}
    </div>
    </div>
    """

    components.html(mermaid_chart, height=280, scrolling=False)

    # Legend
    st.markdown(
        """
        <div style="display: flex; gap: 1rem; justify-content: center; margin-top: 0.5rem; flex-wrap: wrap;">
            <span style="font-size: 0.72rem; color: var(--text-muted);">
                ⚪ <span style="color: #94a3b8;">Pending</span>
            </span>
            <span style="font-size: 0.72rem; color: var(--text-muted);">
                🟡 <span style="color: #f59e0b;">Active</span>
            </span>
            <span style="font-size: 0.72rem; color: var(--text-muted);">
                🟢 <span style="color: #10b981;">Complete</span>
            </span>
        </div>
        """,
        unsafe_allow_html=True,
    )


def _render_crew_workflow(completed: set):
    """Render the CrewAI sequential workflow."""

    crew_agents = [
        ("planner", "📋 Planner"),
        ("researcher", "🔍 Researcher"),
        ("analyst", "📊 Analyst"),
        ("reviewer", "✅ Reviewer"),
        ("writer", "✍️ Writer"),
    ]

    mermaid_chart = """
    <div style="
        background: rgba(15, 15, 26, 0.7);
        border: 1px solid rgba(6, 182, 212, 0.2);
        border-radius: 12px;
        padding: 1.5rem;
        margin: 0.5rem 0;
    ">
    <script src="https://cdn.jsdelivr.net/npm/mermaid@10/dist/mermaid.min.js"></script>
    <script>
        mermaid.initialize({
            startOnLoad: true,
            theme: 'dark',
            themeVariables: {
                primaryColor: '#06b6d4',
                primaryTextColor: '#f1f5f9',
                primaryBorderColor: '#0891b2',
                lineColor: '#64748b',
                fontFamily: 'Inter, sans-serif',
                fontSize: '13px'
            }
        });
    </script>
    <div class="mermaid">
    graph LR
        START(("🚀 Start")) --> planner["📋 Planner<br/>Agent"]
        planner --> researcher["🔍 Researcher<br/>Agent"]
        researcher --> analyst["📊 Analyst<br/>Agent"]
        analyst --> reviewer["✅ Reviewer<br/>Agent"]
        reviewer --> writer["✍️ Writer<br/>Agent"]
        writer --> END(("📄 Report"))

        style START fill:#06b6d4,stroke:#0891b2,color:#fff
        style END fill:#10b981,stroke:#059669,color:#fff
        style planner fill:#1e1e32,stroke:#4a4a6a,color:#94a3b8
        style researcher fill:#1e1e32,stroke:#4a4a6a,color:#94a3b8
        style analyst fill:#1e1e32,stroke:#4a4a6a,color:#94a3b8
        style reviewer fill:#1e1e32,stroke:#4a4a6a,color:#94a3b8
        style writer fill:#1e1e32,stroke:#4a4a6a,color:#94a3b8
    </div>
    </div>
    """

    components.html(mermaid_chart, height=250, scrolling=False)

    st.markdown(
        """
        <div style="text-align: center; margin-top: 0.5rem;">
            <span class="badge badge-cyan">🚀 CrewAI Sequential Pipeline</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
