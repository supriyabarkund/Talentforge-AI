# 🤖 TalentForge AI — AI-Powered HR Orchestrator

TalentForge AI is a premium, state-of-the-art AI-powered HR Assistant and workflow orchestrator. It automates common HR workflows such as query answering over HR policy manuals via RAG (Retrieval-Augmented Generation), candidate resume parsing/screening, employee leave balance tracking, employee record updates, calculator operations, and sending email summaries.

---

## 🏗️ Core Architecture & Routing Workflow

TalentForge AI implements a **dual-engine architecture** that dynamically routes incoming requests based on user intent. When a user submits a query through the UI or API:

```mermaid
graph TD
    UserQuery[User Query / Prompt] --> Router{WorkflowRouter}
    
    %% Recruitment Workflow
    Router -- "Matches Recruitment Keywords<br>(resume, candidate, interview, etc.)" --> CrewAI[CrewAI Recruitment Pipeline]
    subgraph CrewAI Pipeline
        Planner[Planner Agent] --> Researcher[Researcher Agent]
        Researcher --> Analyst[Analyst Agent]
        Analyst --> Reviewer[Reviewer Agent]
        Reviewer --> Writer[Writer Agent]
        Researcher -- "Uses Crew Tools" --> CrewTools[Resume & Policy Tools]
    end
    CrewAI --> OutputCrew[Professional HR Report]
    
    %% LangGraph Workflow
    Router -- "All Other Queries" --> LangGraph[LangGraph State Machine]
    subgraph LangGraph Flow
        Classify[1. Classify Request Node] --> RetrieveMem[2. Retrieve Memory Node]
        RetrieveMem --> NeedTool{Need Tool Router?}
        NeedTool -- "Yes" --> ExecTool[3. Execute Tool Node]
        NeedTool -- "No" --> GenResp[4. Generate Response Node]
        ExecTool --> GenResp
        GenResp --> StoreMem[5. Store Memory Node]
    end
    LangGraph --> OutputGraph[Structured AI Response]

    %% Styles
    classDef highlight fill:#a78bfa,stroke:#7c3aed,stroke-width:2px,color:#fff;
    class Router,CrewAI,LangGraph highlight;
```

### 1. Dual Execution Engines
*   **LangGraph Routing Workflow (`graph` path)**: Used for transactional or question-answering HR tasks. The state graph sequentially:
    1.  Classifies user intent, detecting required tools, action names, and input arguments.
    2.  Retrieves historical conversational memory (both short-term sliding context and long-term vector-based logs).
    3.  Dynamically calls registered tools (such as employee details modifications, leave applications, or policy queries).
    4.  Generates a refined response using contextual guidelines.
    5.  Stores the new conversation block back into persistence.
*   **CrewAI Recruitment Pipeline (`crew` path)**: Activated automatically when the query involves resume analysis, recruitment, or candidate assessment. It coordinates 5 collaborative, role-playing agents in a sequential flow:
    *   **Planner**: Formulates an actionable plan for screening or assessment.
    *   **Researcher**: Collects candidate and policy info using custom tools.
    *   **Analyst**: Evaluates strengths, gaps, and criteria matching.
    *   **Reviewer**: Proofreads and validates evaluation accuracy.
    *   **Writer**: Produces a final, well-structured, professional HR report.

---

## 🛠️ Specialized System Tools & Services

All operational features are encapsulated as modular tools registered within the system registry:

| Tool / Service Name | Python Module | Supported Actions & Purpose |
| :--- | :--- | :--- |
| **Employee Tool** | [employee_tool.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/tools/employee_tool.py) | `get_employee`, `list_employees`, `count_employees`, `create_employee`, `edit_employee`, `delete_employee`. |
| **Leave Tool** | [leave_tool.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/tools/leave_tool.py) | `get_leave_balance`, `get_leave_by_type`, `get_total_leave_balance`, `can_apply_leave`, `apply_leave`. |
| **Policy Tool** | [policy_tool.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/tools/policy_tool.py) | `get_policy_by_id`, `get_policy_by_title`, `get_policies_by_category`, `search_policy`, `get_all_policies`, `get_policy_titles`, `get_policy_description`, `ask_policy` (via RAG). |
| **Calculator Tool** | [calculator_tool.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/tools/calculator_tool.py) | `calculate` (add, subtract, etc.), `square_root`, `absolute`, `maximum`, `minimum`, `average`, `percentage`, `round_number`. |
| **Email Tool** | [email_tool.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/tools/email_tool.py) | `send_email`, `validate_email`, `count_recipients`, `preview_email`. |
| **Resume Parser Tool** | [resume_parser_tool.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/tools/resume_parser_tool.py) | `parse_resume` (extract name, email, phone, skills, experience, education). |
| **PDF Tool** | [pdf_tool.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/tools/pdf_tool.py) | `read_pdf`, `get_page_count`, `extract_page`, `contains_keyword`, `word_count`. |
| **RAG Service**| [rag_service.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/rag/rag_service.py) | Orchestrates RAG context retrieval and response generation. |
| **Memory Manager** | [memory_manager.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/src/talentforge/memory/memory_manager.py) | Manages short-term memory (recent history sliding window) and long-term vector memory (ChromaDB persistence). |

---

## 🎨 Premium Streamlit Dashboard UI

The user interface ([streamlit_app.py](file:///c:/Users/Siddharth/Downloads/TalentForge_AI/streamlit_app.py)) provides rich dashboard observability:
1.  **Main Chat Panel**: Multi-turn conversation with LLM responses and formatting.
2.  **Interactive Status Bar**: Shows the current agent in focus (e.g., *CrewAI Pipeline* vs *LangGraph Router*).
3.  **Workflow Visualizer**: Highlights which nodes in the LangGraph DAG were traversed for the active request.
4.  **Tool Execution Log**: Renders structured tables and syntax-highlighted previews of tool inputs/outputs.
5.  **Memory Inspector**: Shows real-term vector retrieved documents and conversation logs currently injected into context.
6.  **Upload Panel**: Allows drag-and-drop of policy PDFs (reindexing ChromaDB dynamically) or resume PDFs.
7.  **LangSmith Trace Triggers**: One-click shortcuts to trace agent outputs.

---

## ⚙️ Configuration & Environment Variables

Create a `.env` file in the project root directory and define the following variables:

```ini
# LLM Providers Configuration
GROQ_API_KEY=gsk_your_groq_api_key_here
GROQ_MODEL=llama-3.3-70b-versatile

# ChromaDB & Vector Embedding Setup
CHROMA_EMBEDDING_MODEL=all-MiniLM-L6-v2
```

---

## 🚀 Getting Started

### 1. Prerequisites & Installation
Ensure you have Python 3.10+ installed.

1.  Clone the repository and navigate to the project directory:
2.  Create and activate a virtual environment:
    ```bash
    python -m venv .venv
    .venv\Scripts\activate      # Windows
    source .venv/bin/activate    # macOS/Linux
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```

### 2. Ingesting Initial HR Policies
TalentForge AI uses retrieval over stored PDF files. Place your PDF documents (e.g., `leave_policy.pdf`, `wfh_policy.pdf`) in the directory configured under settings (defaulting to `data/policies/`).
Run the indexer script to chunk, embed, and store them into ChromaDB:
```bash
python scripts/index_policies.py
```

### 3. Launching the Services

*   **FastAPI REST Backend API**:
    To run the FastAPI server (providing REST access to chat pipelines, document uploads, and parsing triggers):
    ```bash
    uvicorn talentforge.main:app --reload
    ```
    *Open [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) to view interactive Swagger API documentation.*

*   **Streamlit Web Interface Dashboard**:
    To launch the interactive, dark-mode user dashboard:
    ```bash
    streamlit run streamlit_app.py
    ```
    *This will spin up a local server, usually opening at [http://localhost:8501](http://localhost:8501).*

---

## 🧪 Running Tests

A suite of unit tests validates the tool outputs and configurations. Run the tests using `pytest`:
```bash
pytest tests
```

---

## 📁 Repository Structure

```text
├── README.md                           # This documentation entry point
├── requirements.txt                    # Project dependencies
├── streamlit_app.py                    # Streamlit entry point
├── parse_pdf_tool.py                   # Script to test PDF parsing
├── test_groq.py                        # Script to test Groq connection
├── data/                               # Policy documents and Chroma database store
│   ├── policies/                       # Source HR policy PDF files
│   └── db/                             # ChromaDB persistent store files
├── scripts/
│   └── index_policies.py               # CLI tool to index policy PDFs into vector database
├── src/
│   └── talentforge/
│       ├── main.py                     # FastAPI backend application setup
│       ├── api/                        # REST routes (chat, policies, resumes)
│       ├── core/                       # App settings and environment load configurations
│       ├── schemas/                    # Pydantic models and LangGraph states
│       ├── services/                   # Context builder, workflow router, tool registry
│       ├── llm/                        # ChatGroq LLM service wrapper
│       ├── memory/                     # short_term_memory and ChromaDB long_term_memory
│       ├── rag/                        # Chunker, retriever, policy indexer and RAG service
│       ├── tools/                      # Base definitions and core tools (employee, leave, etc.)
│       ├── crew/                       # CrewAI agents, tasks, prompts, patches, and tools
│       │   └── tools/                  # PolicyCrewTool and ResumeCrewTool
│       ├── graph/                      # LangGraph builders, state nodes, and logic routers
│       └── ui/                         # Streamlit custom styles and widgets
└── tests/                              # Pytest test suites mapped by component
    └── talentforge/
        ├── services/
        └── tools/
```