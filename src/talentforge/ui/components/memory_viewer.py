"""
Memory viewer — inspector for short-term and long-term memory.
"""

import streamlit as st

from talentforge.memory.memory_manager import MemoryManager


def _get_memory_manager() -> MemoryManager:
    """Get or create the shared MemoryManager instance."""
    if "memory_manager_ui" not in st.session_state:
        st.session_state.memory_manager_ui = MemoryManager()
    return st.session_state.memory_manager_ui


def render_memory_viewer(memory_manager: MemoryManager | None = None):
    """Render the memory viewer panel with short-term and long-term tabs."""

    mm = memory_manager or _get_memory_manager()

    st.markdown(
        """
        <div class="glass-card">
            <h4>🧠 Memory Inspector</h4>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_short, tab_long = st.tabs(["💭 Short-Term", "📚 Long-Term"])

    # ── Short-Term Memory ──
    with tab_short:
        try:
            history = mm.short_memory.history()

            if history:
                st.markdown(
                    f'<span class="badge badge-violet">{len(history)} messages</span>',
                    unsafe_allow_html=True,
                )
                st.markdown("", unsafe_allow_html=True)

                for msg in history:
                    role_class = "user" if msg.role == "user" else "assistant"
                    st.markdown(
                        f"""
                        <div class="memory-entry">
                            <span class="role-badge {role_class}">{msg.role}</span>
                            <span style="font-size: 0.8rem; color: var(--text-primary); margin-left: 8px;">
                                {msg.content[:200]}{"..." if len(msg.content) > 200 else ""}
                            </span>
                        </div>
                        """,
                        unsafe_allow_html=True,
                    )
            else:
                st.markdown(
                    """
                    <div class="empty-state" style="padding: 1rem;">
                        <div class="empty-icon">💭</div>
                        <p>No conversation history yet</p>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        except Exception as e:
            st.markdown(
                f'<p style="font-size: 0.75rem; color: var(--text-muted);">Error loading short-term memory: {e}</p>',
                unsafe_allow_html=True,
            )

    # ── Long-Term Memory ──
    with tab_long:
        # Search box
        search_query = st.text_input(
            "Search memory",
            placeholder="Search stored documents...",
            key="memory_search",
            label_visibility="collapsed",
        )

        # Filter
        mem_filter = st.selectbox(
            "Filter by type",
            ["All", "Chat", "Policy", "Resume"],
            key="memory_filter",
            label_visibility="collapsed",
        )

        if search_query and search_query.strip():
            try:
                filter_type = None
                if mem_filter != "All":
                    filter_type = mem_filter.lower()

                if filter_type:
                    results = mm.long_memory.search(
                        search_query.strip(),
                        document_type=filter_type,
                        limit=5,
                    )
                else:
                    results = mm.long_memory.search(
                        search_query.strip(), limit=5
                    )

                if results:
                    st.markdown(
                        f'<span class="badge badge-emerald">{len(results)} results</span>',
                        unsafe_allow_html=True,
                    )
                    for i, doc in enumerate(results):
                        with st.expander(
                            f"📄 Result {i + 1}",
                            expanded=i == 0,
                        ):
                            st.text(doc[:500] if len(doc) > 500 else doc)
                else:
                    st.markdown(
                        '<p style="font-size: 0.75rem; color: var(--text-muted);">No matching documents found.</p>',
                        unsafe_allow_html=True,
                    )
            except Exception as e:
                st.markdown(
                    f'<p style="font-size: 0.75rem; color: var(--text-muted);">Search error: {e}</p>',
                    unsafe_allow_html=True,
                )
        else:
            # Show stats
            try:
                collection = mm.long_memory.collection
                count = collection.count()
                st.markdown(
                    f"""
                    <div class="metric-card" style="margin-top: 0.5rem;">
                        <div class="metric-value">{count}</div>
                        <div class="metric-label">Documents in ChromaDB</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            except Exception:
                st.markdown(
                    '<p style="font-size: 0.75rem; color: var(--text-muted);">ChromaDB not available.</p>',
                    unsafe_allow_html=True,
                )
