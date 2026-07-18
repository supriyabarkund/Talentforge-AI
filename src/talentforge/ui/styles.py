"""
Custom CSS theme for TalentForge AI Streamlit UI.
Premium dark-mode glassmorphism design.
"""


def get_custom_css() -> str:
    return """
    <style>
    /* ── Google Font ── */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');

    /* ── Root Variables ── */
    :root {
        --bg-primary: #0f0f1a;
        --bg-secondary: #1a1a2e;
        --bg-card: rgba(30, 30, 50, 0.6);
        --bg-card-hover: rgba(40, 40, 65, 0.7);
        --border-glass: rgba(124, 58, 237, 0.15);
        --border-glass-hover: rgba(124, 58, 237, 0.35);
        --accent-violet: #7c3aed;
        --accent-violet-light: #a78bfa;
        --accent-cyan: #06b6d4;
        --accent-emerald: #10b981;
        --accent-amber: #f59e0b;
        --accent-rose: #f43f5e;
        --text-primary: #f1f5f9;
        --text-secondary: #94a3b8;
        --text-muted: #a1b0cb;
        --shadow-glow: 0 0 20px rgba(124, 58, 237, 0.15);
        --shadow-card: 0 8px 32px rgba(0, 0, 0, 0.3);
        --transition-smooth: all 0.3s cubic-bezier(0.4, 0, 0.2, 1);
    }

    /* ── Global Overrides ── */
    .stApp {
        background: linear-gradient(135deg, var(--bg-primary) 0%, var(--bg-secondary) 50%, #16213e 100%) !important;
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
        color: var(--text-primary) !important;
    }

    /* Main content area */
    .main .block-container {
        padding-top: 2rem !important;
        padding-bottom: 2rem !important;
        max-width: 1200px !important;
    }

    /* ── Header Styling ── */
    .app-header {
        background: linear-gradient(135deg, rgba(124, 58, 237, 0.12) 0%, rgba(6, 182, 212, 0.08) 100%);
        border: 1px solid var(--border-glass);
        border-radius: 16px;
        padding: 1.5rem 2rem;
        margin-bottom: 1.5rem;
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        box-shadow: var(--shadow-glow);
    }
    .app-header h1 {
        font-family: 'Inter', sans-serif !important;
        font-weight: 800 !important;
        font-size: 2rem !important;
        background: linear-gradient(135deg, var(--accent-violet-light) 0%, var(--accent-cyan) 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0 !important;
        letter-spacing: -0.5px;
    }
    .app-header p {
        color: var(--text-secondary) !important;
        font-size: 0.9rem !important;
        margin: 0.25rem 0 0 0 !important;
    }

    /* ── Sidebar Styling ── */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #0d0d1a 0%, #151528 100%) !important;
        border-right: 1px solid var(--border-glass) !important;
    }
    section[data-testid="stSidebar"] .block-container {
        padding-top: 1.5rem !important;
    }
    section[data-testid="stSidebar"] h1,
    section[data-testid="stSidebar"] h2,
    section[data-testid="stSidebar"] h3 {
        color: var(--text-primary) !important;
        font-family: 'Inter', sans-serif !important;
    }

    /* ── Glass Card ── */
    .glass-card {
        background: var(--bg-card);
        border: 1px solid var(--border-glass);
        border-radius: 12px;
        padding: 1.25rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        box-shadow: var(--shadow-card);
        transition: var(--transition-smooth);
    }
    .glass-card:hover {
        background: var(--bg-card-hover);
        border-color: var(--border-glass-hover);
        box-shadow: var(--shadow-glow);
    }
    .glass-card h4 {
        color: var(--accent-violet-light) !important;
        font-weight: 600 !important;
        margin-bottom: 0.75rem !important;
        font-size: 0.95rem !important;
    }

    /* ── Chat Bubbles ── */
    .chat-container {
        max-height: 500px;
        overflow-y: auto;
        padding: 1rem 0;
        scroll-behavior: smooth;
    }
    .chat-msg {
        display: flex;
        margin-bottom: 1rem;
        animation: fadeInUp 0.3s ease-out;
    }
    .chat-msg.user {
        justify-content: flex-end;
    }
    .chat-msg.assistant {
        justify-content: flex-start;
    }
    .chat-bubble {
        max-width: 80%;
        padding: 0.85rem 1.15rem;
        border-radius: 16px;
        font-size: 0.9rem;
        line-height: 1.55;
        word-wrap: break-word;
        box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
    }
    .chat-bubble.user {
        background: linear-gradient(135deg, var(--accent-violet) 0%, #5b21b6 100%);
        color: white;
        border-bottom-right-radius: 4px;
    }
    .chat-bubble.assistant {
        background: rgba(30, 30, 55, 0.85);
        border: 1px solid var(--border-glass);
        color: var(--text-primary);
        border-bottom-left-radius: 4px;
        backdrop-filter: blur(8px);
    }
    .chat-timestamp {
        font-size: 0.65rem;
        color: var(--text-muted);
        margin-top: 0.3rem;
        opacity: 0.7;
    }
    .chat-bubble.user .chat-timestamp {
        text-align: right;
    }

    /* ── Agent Status ── */
    .agent-status-bar {
        background: var(--bg-card);
        border: 1px solid var(--border-glass);
        border-radius: 12px;
        padding: 0.85rem 1.25rem;
        margin-bottom: 1rem;
        backdrop-filter: blur(12px);
        display: flex;
        align-items: center;
        gap: 0.75rem;
    }
    .status-dot {
        width: 10px;
        height: 10px;
        border-radius: 50%;
        display: inline-block;
    }
    .status-dot.active {
        background: var(--accent-emerald);
        box-shadow: 0 0 8px var(--accent-emerald);
        animation: pulse 1.5s infinite;
    }
    .status-dot.idle {
        background: var(--text-muted);
    }
    .status-dot.pending {
        background: var(--text-muted);
        opacity: 0.4;
    }
    .status-dot.complete {
        background: var(--accent-emerald);
    }
    .status-dot.processing {
        background: var(--accent-amber);
        box-shadow: 0 0 8px var(--accent-amber);
        animation: pulse 1s infinite;
    }

    /* ── Workflow Node Pills ── */
    .wf-node {
        display: inline-flex;
        align-items: center;
        gap: 6px;
        padding: 0.35rem 0.75rem;
        border-radius: 20px;
        font-size: 0.75rem;
        font-weight: 500;
        margin: 0.2rem;
        transition: var(--transition-smooth);
    }
    .wf-node.pending {
        background: rgba(100, 116, 139, 0.15);
        color: var(--text-muted);
        border: 1px solid rgba(100, 116, 139, 0.2);
    }
    .wf-node.active {
        background: rgba(245, 158, 11, 0.15);
        color: var(--accent-amber);
        border: 1px solid rgba(245, 158, 11, 0.3);
        box-shadow: 0 0 12px rgba(245, 158, 11, 0.15);
    }
    .wf-node.complete {
        background: rgba(16, 185, 129, 0.15);
        color: var(--accent-emerald);
        border: 1px solid rgba(16, 185, 129, 0.3);
    }

    /* ── Tool Log Entries ── */
    .tool-log-entry {
        background: var(--bg-card);
        border-left: 3px solid var(--accent-cyan);
        border-radius: 0 8px 8px 0;
        padding: 0.75rem 1rem;
        margin-bottom: 0.5rem;
        font-size: 0.82rem;
    }
    .tool-log-entry .tool-name {
        color: var(--accent-cyan) !important;
        font-weight: 600;
    }
    .tool-log-entry .tool-action {
        color: var(--accent-violet-light) !important;
    }
    .tool-log-entry .tool-time {
        color: var(--text-muted) !important;
        font-size: 0.7rem;
    }
    .tool-log-entry.tool-employee { border-left-color: #3b82f6; }
    .tool-log-entry.tool-leave { border-left-color: var(--accent-emerald); }
    .tool-log-entry.tool-policy { border-left-color: var(--accent-violet); }
    .tool-log-entry.tool-calculator { border-left-color: var(--accent-amber); }
    .tool-log-entry.tool-email { border-left-color: var(--accent-rose); }
    .tool-log-entry.tool-resume { border-left-color: var(--accent-cyan); }
    .tool-log-entry.tool-pdf { border-left-color: #8b5cf6; }

    /* ── Memory Table ── */
    .memory-entry {
        background: var(--bg-card);
        border: 1px solid rgba(100, 116, 139, 0.1);
        border-radius: 8px;
        padding: 0.65rem 1rem;
        margin-bottom: 0.4rem;
        font-size: 0.82rem;
    }
    .memory-entry .role-badge {
        display: inline-block;
        padding: 0.15rem 0.5rem;
        border-radius: 10px;
        font-size: 0.7rem;
        font-weight: 600;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }
    .role-badge.user {
        background: rgba(124, 58, 237, 0.2) !important;
        color: var(--accent-violet-light) !important;
    }
    .role-badge.assistant {
        background: rgba(6, 182, 212, 0.2) !important;
        color: var(--accent-cyan) !important;
    }

    /* ── Metric Cards ── */
    .metric-card {
        background: var(--bg-card);
        border: 1px solid var(--border-glass);
        border-radius: 12px;
        padding: 1rem;
        text-align: center;
        backdrop-filter: blur(12px);
    }
    .metric-card .metric-value {
        font-size: 1.75rem;
        font-weight: 700;
        background: linear-gradient(135deg, var(--accent-violet-light), var(--accent-cyan));
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
    }
    .metric-card .metric-label {
        font-size: 0.75rem;
        color: var(--text-secondary);
        text-transform: uppercase;
        letter-spacing: 1px;
        margin-top: 0.25rem;
    }

    /* ── Buttons ── */
    .stButton > button {
        background: linear-gradient(135deg, var(--accent-violet) 0%, #5b21b6 100%) !important;
        color: white !important;
        border: none !important;
        border-radius: 10px !important;
        padding: 0.5rem 1.5rem !important;
        font-weight: 600 !important;
        font-family: 'Inter', sans-serif !important;
        transition: var(--transition-smooth) !important;
        box-shadow: 0 4px 15px rgba(124, 58, 237, 0.25) !important;
    }
    .stButton > button:hover {
        transform: translateY(-2px) !important;
        box-shadow: 0 6px 20px rgba(124, 58, 237, 0.4) !important;
    }

    /* ── File Uploader ── */
    section[data-testid="stFileUploader"] {
        background: var(--bg-card) !important;
        border: 1px dashed var(--border-glass) !important;
        border-radius: 12px !important;
        padding: 1rem !important;
    }
    section[data-testid="stFileUploader"]:hover {
        border-color: var(--accent-violet) !important;
    }

    /* ── Expander ── */
    .streamlit-expanderHeader {
        background: var(--bg-card) !important;
        border: 1px solid var(--border-glass) !important;
        border-radius: 10px !important;
        color: var(--text-primary) !important;
        font-weight: 500 !important;
    }
    .streamlit-expanderContent {
        background: rgba(15, 15, 26, 0.5) !important;
        border: 1px solid var(--border-glass) !important;
        border-top: none !important;
        border-radius: 0 0 10px 10px !important;
    }

    /* ── Tabs ── */
    .stTabs [data-baseweb="tab-list"] {
        gap: 4px;
        background: var(--bg-card);
        border-radius: 10px;
        padding: 4px;
        border: 1px solid var(--border-glass);
    }
    .stTabs [data-baseweb="tab"] {
        border-radius: 8px !important;
        color: var(--text-secondary) !important;
        font-family: 'Inter', sans-serif !important;
        font-weight: 500 !important;
        padding: 0.5rem 1rem !important;
    }
    .stTabs [aria-selected="true"] {
        background: linear-gradient(135deg, var(--accent-violet), #5b21b6) !important;
        color: white !important;
    }

    /* ── Text Input ── */
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: rgba(30, 30, 50, 0.6) !important;
        border: 1px solid var(--border-glass) !important;
        border-radius: 10px !important;
        color: var(--text-primary) !important;
        font-family: 'Inter', sans-serif !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: var(--accent-violet) !important;
        box-shadow: 0 0 0 2px rgba(124, 58, 237, 0.2) !important;
    }

    /* ── Selectbox ── */
    .stSelectbox > div > div {
        background: rgba(30, 30, 50, 0.6) !important;
        border: 1px solid var(--border-glass) !important;
        border-radius: 10px !important;
        color: var(--text-primary) !important;
    }

    /* ── Scrollbar ── */
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }
    ::-webkit-scrollbar-track {
        background: transparent;
    }
    ::-webkit-scrollbar-thumb {
        background: rgba(124, 58, 237, 0.3);
        border-radius: 3px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(124, 58, 237, 0.5);
    }

    /* ── Animations ── */
    @keyframes pulse {
        0%, 100% { opacity: 1; }
        50% { opacity: 0.4; }
    }
    @keyframes fadeInUp {
        from {
            opacity: 0;
            transform: translateY(10px);
        }
        to {
            opacity: 1;
            transform: translateY(0);
        }
    }
    @keyframes slideIn {
        from {
            opacity: 0;
            transform: translateX(-10px);
        }
        to {
            opacity: 1;
            transform: translateX(0);
        }
    }

    /* ── Divider ── */
    .section-divider {
        border: none;
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--border-glass), transparent);
        margin: 1.5rem 0;
    }

    /* ── Badge ── */
    .badge {
        display: inline-block;
        padding: 0.2rem 0.6rem;
        border-radius: 12px;
        font-size: 0.7rem;
        font-weight: 600;
        letter-spacing: 0.3px;
    }
    .badge-violet {
        background: rgba(124, 58, 237, 0.2) !important;
        color: var(--accent-violet-light) !important;
    }
    .badge-cyan {
        background: rgba(6, 182, 212, 0.2) !important;
        color: var(--accent-cyan) !important;
    }
    .badge-emerald {
        background: rgba(16, 185, 129, 0.2) !important;
        color: var(--accent-emerald) !important;
    }
    .badge-amber {
        background: rgba(245, 158, 11, 0.2) !important;
        color: var(--accent-amber) !important;
    }
    .badge-rose {
        background: rgba(244, 63, 94, 0.2) !important;
        color: var(--accent-rose) !important;
    }

    /* ── Trace Link ── */
    .trace-link {
        display: inline-flex;
        align-items: center;
        gap: 8px;
        padding: 0.6rem 1.2rem;
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.12), rgba(124, 58, 237, 0.12));
        border: 1px solid rgba(6, 182, 212, 0.25);
        border-radius: 10px;
        color: var(--accent-cyan) !important;
        text-decoration: none !important;
        font-weight: 500;
        font-size: 0.85rem;
        transition: var(--transition-smooth);
    }
    .trace-link:hover {
        background: linear-gradient(135deg, rgba(6, 182, 212, 0.2), rgba(124, 58, 237, 0.2));
        border-color: var(--accent-cyan);
        box-shadow: 0 0 15px rgba(6, 182, 212, 0.15);
        transform: translateY(-1px);
    }

    /* ── Empty State ── */
    .empty-state {
        text-align: center;
        padding: 2.5rem 1rem;
        color: var(--text-muted);
    }
    .empty-state .empty-icon {
        font-size: 2.5rem;
        margin-bottom: 0.75rem;
        opacity: 0.5;
    }
    .empty-state p {
        font-size: 0.85rem;
        margin: 0;
    }

    /* ── Streamlit Overrides ── */
    h1, h2, h3, h4, h5, h6 {
        font-family: 'Inter', sans-serif !important;
        color: var(--text-primary) !important;
    }
    p, li {
        font-family: 'Inter', sans-serif !important;
    }
    .stMarkdown {
        color: var(--text-primary) !important;
    }

    /* Ensure all text inside sidebars and expanders is light-colored */
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] li,
    [data-testid="stSidebar"] strong,
    [data-testid="stSidebar"] span:not(.badge):not(.role-badge),
    .streamlit-expanderContent p,
    .streamlit-expanderContent strong,
    .streamlit-expanderContent span:not(.badge):not(.role-badge),
    .stTabs p,
    .stTabs strong,
    .stTabs span:not(.badge):not(.role-badge) {
        color: var(--text-primary) !important;
    }

    /* Hide Streamlit branding */
    #MainMenu { visibility: hidden; }
    footer { visibility: hidden; }
    header[data-testid="stHeader"] {
        background: transparent !important;
    }
    </style>
    """
