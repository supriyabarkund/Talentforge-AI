"""
Upload panel component — resume and policy file uploaders.
"""

import os
import tempfile
from pathlib import Path

import streamlit as st

from talentforge.core.config import settings
from talentforge.rag.policy_indexer import PolicyIndexer
from talentforge.services.resume_parser import ResumeService


def _init_upload_state():
    """Initialize upload-related session state."""
    if "parsed_resumes" not in st.session_state:
        st.session_state.parsed_resumes = []
    if "indexer" not in st.session_state:
        st.session_state.indexer = PolicyIndexer()
    if "resume_service" not in st.session_state:
        st.session_state.resume_service = ResumeService()


def render_upload_panel():
    """Render the upload panel with resume and policy tabs."""
    _init_upload_state()

    st.markdown(
        """
        <div class="glass-card">
            <h4>📂 Upload Center</h4>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_resume, tab_policy = st.tabs(["📄 Resume", "📋 Policy"])

    # ── Resume Upload ──
    with tab_resume:
        resume_file = st.file_uploader(
            "Upload Resume (PDF)",
            type=["pdf"],
            key="resume_uploader",
            help="Upload a candidate resume to parse",
        )

        if resume_file is not None:
            with tempfile.NamedTemporaryFile(
                delete=False, suffix=".pdf"
            ) as tmp:
                tmp.write(resume_file.getvalue())
                tmp_path = tmp.name

            try:
                with st.spinner("Parsing resume..."):
                    resume = st.session_state.resume_service.parse_resume(
                        tmp_path
                    )

                # Display parsed resume in a styled card
                st.markdown(
                    f"""
                    <div class="glass-card" style="border-left: 3px solid var(--accent-cyan);">
                        <h4 style="color: var(--accent-cyan) !important;">
                            ✅ Resume Parsed
                        </h4>
                        <div style="font-size: 0.82rem;">
                            <p><span class="badge badge-cyan">Name</span>
                               &nbsp; {resume.name or "N/A"}</p>
                            <p><span class="badge badge-violet">Email</span>
                               &nbsp; {resume.email or "N/A"}</p>
                            <p><span class="badge badge-emerald">Phone</span>
                               &nbsp; {resume.phone or "N/A"}</p>
                            <p><span class="badge badge-amber">Experience</span>
                               &nbsp; {f"{resume.experience} years" if resume.experience else "N/A"}</p>
                            <p><span class="badge badge-violet">Skills</span>
                               &nbsp; {", ".join(resume.skills) if resume.skills else "N/A"}</p>
                            <p><span class="badge badge-rose">Education</span>
                               &nbsp; {", ".join(resume.education) if resume.education else "N/A"}</p>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

                st.session_state.parsed_resumes.append(
                    {
                        "filename": resume_file.name,
                        "data": {
                            "name": resume.name,
                            "email": resume.email,
                            "phone": resume.phone,
                            "experience": resume.experience,
                            "skills": resume.skills,
                            "education": resume.education,
                        },
                    }
                )
            except Exception as e:
                st.error(f"Failed to parse resume: {e}")
            finally:
                if os.path.exists(tmp_path):
                    os.remove(tmp_path)

    # ── Policy Upload ──
    with tab_policy:
        policy_file = st.file_uploader(
            "Upload Policy (PDF)",
            type=["pdf"],
            key="policy_uploader",
            help="Upload an HR policy document to index",
        )

        if policy_file is not None:
            policy_dir = Path(settings.POLICY_DIR)
            policy_dir.mkdir(parents=True, exist_ok=True)

            destination = policy_dir / policy_file.name

            with open(destination, "wb") as f:
                f.write(policy_file.getvalue())

            try:
                with st.spinner("Indexing policy..."):
                    st.session_state.indexer.index_policy(destination)

                st.success(f"✅ **{policy_file.name}** indexed successfully!")
            except Exception as e:
                st.error(f"Failed to index policy: {e}")

        # ── List Indexed Policies ──
        st.markdown('<hr class="section-divider">', unsafe_allow_html=True)
        st.markdown(
            '<p style="font-size: 0.8rem; color: var(--text-secondary); font-weight: 600;">'
            "📚 Indexed Policies</p>",
            unsafe_allow_html=True,
        )

        try:
            result = st.session_state.indexer.list_policies()
            files = sorted(
                {
                    m["file"]
                    for m in result.get("metadatas", [])
                    if m and "file" in m
                }
            )

            if files:
                for fname in files:
                    col_name, col_del = st.columns([4, 1])
                    with col_name:
                        st.markdown(
                            f'<span style="font-size: 0.8rem;">📄 {fname}</span>',
                            unsafe_allow_html=True,
                        )
                    with col_del:
                        if st.button(
                            "✕",
                            key=f"del_{fname}",
                            help=f"Delete {fname}",
                        ):
                            st.session_state.indexer.delete_policy(fname)
                            # Also delete the physical file
                            phys = Path(settings.POLICY_DIR) / fname
                            if phys.exists():
                                phys.unlink()
                            st.rerun()
            else:
                st.markdown(
                    '<p style="font-size: 0.75rem; color: var(--text-muted);">'
                    "No policies indexed yet.</p>",
                    unsafe_allow_html=True,
                )
        except Exception:
            st.markdown(
                '<p style="font-size: 0.75rem; color: var(--text-muted);">'
                "No policies indexed yet.</p>",
                unsafe_allow_html=True,
            )
