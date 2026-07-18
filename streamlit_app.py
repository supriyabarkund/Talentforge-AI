"""
TalentForge AI — Streamlit Entry Point

Run with:
    streamlit run streamlit_app.py
"""

import sys
from pathlib import Path

# Ensure src is on path for imports
sys.path.insert(0, str(Path(__file__).resolve().parent / "src"))

from talentforge.ui.app import main

main()
