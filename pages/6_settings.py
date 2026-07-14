"""
==========================================================
KnowledgeHub AI
Settings
==========================================================

Application settings page.

Author  : Venkat Sai Tagore
Version : 2.0.0
"""

import streamlit as st

from config import (
    APP_NAME,
    APP_VERSION,
    ENVIRONMENT,
    EMBEDDING_MODEL,
    LLM_MODEL,
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    TOP_K_RESULTS
)

from src.vector_store.knowledge_base import KnowledgeBase

from components.theme import load_theme
from components.header import render_header
from components.sidebar import render_sidebar
from components.footer import render_footer
from components.info_card import render_info_card


# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title=f"{APP_NAME} - Settings",
    page_icon="⚙️",
    layout="wide"
)

load_theme()

# ----------------------------------------------------------
# Layout
# ----------------------------------------------------------

render_sidebar()
render_header()

# ----------------------------------------------------------
# Load Knowledge Base
# ----------------------------------------------------------

knowledge_base = KnowledgeBase()

documents = knowledge_base.list_documents()
statistics = knowledge_base.get_statistics()

# ----------------------------------------------------------
# Title
# ----------------------------------------------------------

st.title("⚙️ Settings")

st.write(
    "Manage your KnowledgeHub AI configuration and view system information."
)

# ----------------------------------------------------------
# Application Information
# ----------------------------------------------------------

render_info_card(
    title="Application",
    information={
        "Application": APP_NAME,
        "Version": APP_VERSION,
        "Environment": ENVIRONMENT
    }
)

# ----------------------------------------------------------
# AI Configuration
# ----------------------------------------------------------

render_info_card(
    title="AI Models",
    information={
        "Embedding Model": EMBEDDING_MODEL,
        "LLM Model": LLM_MODEL
    }
)

# ----------------------------------------------------------
# Knowledge Base
# ----------------------------------------------------------

render_info_card(
    title="Knowledge Base",
    information={
        "Total Documents": len(documents),
        "Total Chunks": statistics["total_chunks"],
        "Database Status": "Connected"
    }
)

# ----------------------------------------------------------
# Processing Configuration
# ----------------------------------------------------------

render_info_card(
    title="Document Processing",
    information={
        "Chunk Size": CHUNK_SIZE,
        "Chunk Overlap": CHUNK_OVERLAP,
        "Top K Results": TOP_K_RESULTS
    }
)

# ----------------------------------------------------------
# Future Enterprise Features
# ----------------------------------------------------------

st.subheader("🚀 Enterprise Features")

st.checkbox(
    "Enable OCR (Coming Soon)",
    value=False,
    disabled=True
)

st.checkbox(
    "Enable Hybrid Search (Coming Soon)",
    value=False,
    disabled=True
)

st.checkbox(
    "Enable Multi-user Authentication (Coming Soon)",
    value=False,
    disabled=True
)

st.checkbox(
    "Enable Conversation Memory (Coming Soon)",
    value=False,
    disabled=True
)

st.checkbox(
    "Enable Document Versioning (Coming Soon)",
    value=False,
    disabled=True
)

# ----------------------------------------------------------
# Footer
# ----------------------------------------------------------

render_footer()