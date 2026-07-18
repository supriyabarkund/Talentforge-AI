"""
Chat panel component — full chat experience with message history.
"""

import streamlit as st
from datetime import datetime


def _init_chat_state():
    """Initialize chat-related session state."""
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []


def _render_message(msg: dict):
    """Render a single chat message as a styled bubble."""
    role = msg["role"]
    content = msg["content"]
    timestamp = msg.get("timestamp", "")

    if isinstance(timestamp, datetime):
        time_str = timestamp.strftime("%I:%M %p")
    else:
        time_str = str(timestamp)

    role_class = "user" if role == "user" else "assistant"
    icon = "👤" if role == "user" else "🤖"

    st.markdown(
        f"""
        <div class="chat-msg {role_class}">
            <div class="chat-bubble {role_class}">
                <div style="margin-bottom: 2px;">{icon} <strong>{"You" if role == "user" else "TalentForge AI"}</strong></div>
                <div>{content}</div>
                <div class="chat-timestamp">{time_str}</div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_chat_panel(execute_fn):
    """
    Render the full chat panel.

    Args:
        execute_fn: Callable that takes a query string and returns
                    (response_text, state_dict) tuple.
    """
    _init_chat_state()

    # ── Chat History ──
    if st.session_state.chat_history:
        chat_html_parts = []
        for msg in st.session_state.chat_history:
            role = msg["role"]
            content = msg["content"]
            timestamp = msg.get("timestamp", "")
            if isinstance(timestamp, datetime):
                time_str = timestamp.strftime("%I:%M %p")
            else:
                time_str = str(timestamp)

            role_class = "user" if role == "user" else "assistant"
            icon = "👤" if role == "user" else "🤖"
            label = "You" if role == "user" else "TalentForge AI"

            chat_html_parts.append(
                f"""<div class="chat-msg {role_class}">
                    <div class="chat-bubble {role_class}">
                        <div style="margin-bottom: 2px;">{icon} <strong>{label}</strong></div>
                        <div>{content}</div>
                        <div class="chat-timestamp">{time_str}</div>
                    </div>
                </div>"""
            )

        all_msgs = "\n".join(chat_html_parts)
        st.markdown(
            f'<div class="chat-container" id="chat-scroll">{all_msgs}</div>',
            unsafe_allow_html=True,
        )
        # Auto-scroll to bottom
        st.markdown(
            """<script>
            var chatDiv = document.getElementById('chat-scroll');
            if(chatDiv) chatDiv.scrollTop = chatDiv.scrollHeight;
            </script>""",
            unsafe_allow_html=True,
        )
    else:
        st.markdown(
            """
            <div class="empty-state">
                <div class="empty-icon">💬</div>
                <p>Start a conversation with TalentForge AI</p>
                <p style="font-size: 0.75rem; margin-top: 0.5rem;">
                    Ask about HR policies, employees, leaves, or upload a resume for analysis
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    # ── Divider ──
    st.markdown('<hr class="section-divider">', unsafe_allow_html=True)

    # ── Input & Controls ──
    col_form, col_clear = st.columns([9, 1])

    with col_form:
        with st.form("chat_form", clear_on_submit=True, border=False):
            col_input, col_btn = st.columns([8, 1])
            with col_input:
                user_input = st.text_input(
                    "Message",
                    placeholder="Ask TalentForge AI anything...",
                    label_visibility="collapsed",
                )
            with col_btn:
                send_clicked = st.form_submit_button("🚀", help="Send message")

    with col_clear:
        clear_clicked = st.button("🗑️", key="clear_btn", help="Clear conversation")

    # ── Handle Clear ──
    if clear_clicked:
        st.session_state.chat_history = []
        st.session_state.tool_log = []
        st.session_state.workflow_steps = []
        st.session_state.current_agent = None
        st.rerun()

    # ── Handle Send ──
    if send_clicked and user_input and user_input.strip():
        query = user_input.strip()

        # Add user message
        st.session_state.chat_history.append(
            {
                "role": "user",
                "content": query,
                "timestamp": datetime.now(),
            }
        )

        # Execute workflow
        with st.spinner(""):
            # Show processing indicator
            st.markdown(
                """
                <div class="agent-status-bar">
                    <span class="status-dot processing"></span>
                    <span style="color: var(--accent-amber); font-weight: 500;">
                        Processing your request...
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            try:
                response_text, state = execute_fn(query)

                # Add assistant message
                st.session_state.chat_history.append(
                    {
                        "role": "assistant",
                        "content": response_text,
                        "timestamp": datetime.now(),
                    }
                )
            except Exception as e:
                st.session_state.chat_history.append(
                    {
                        "role": "assistant",
                        "content": f"⚠️ Error: {str(e)}",
                        "timestamp": datetime.now(),
                    }
                )

        st.rerun()

