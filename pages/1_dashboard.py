"""
==========================================================
KnowledgeHub AI
Dashboard
==========================================================

Main dashboard page.

Author  : Venkat Sai Tagore
Version : 2.0.0
"""

import streamlit as st

from config import (
    APP_NAME,
    APP_VERSION,
    EMBEDDING_MODEL,
    LLM_MODEL
)

from src.vector_store.knowledge_base import KnowledgeBase

from components.theme import load_theme
from components.header import render_header
from components.sidebar import render_sidebar
from components.footer import render_footer
from components.metric_card import render_metric_card
from components.info_card import render_info_card
from components.status_badge import render_status_badge


# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title=f"{APP_NAME} - Dashboard",
    page_icon="🧠",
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

total_documents = len(documents)
total_chunks = statistics["total_chunks"]

# ----------------------------------------------------------
# Welcome
# ----------------------------------------------------------

st.title("📊 Dashboard")

st.write(
    "Welcome to KnowledgeHub AI. "
    "Monitor your AI knowledge platform from one place."
)

# ----------------------------------------------------------
# Metrics
# ----------------------------------------------------------

col1, col2, col3, col4 = st.columns(4)

with col1:

    render_metric_card(
        title="Documents",
        value=str(total_documents)
    )

with col2:

    render_metric_card(
        title="Indexed Chunks",
        value=str(total_chunks)
    )

with col3:

    render_metric_card(
        title="Embedding Model",
        value=EMBEDDING_MODEL.split("/")[-1]
    )

with col4:

    render_metric_card(
        title="LLM",
        value=LLM_MODEL.split("/")[-1]
    )

# ----------------------------------------------------------
# Information
# ----------------------------------------------------------

left, right = st.columns([2, 1])

with left:

    render_info_card(
        title="Application Information",
        information={
            "Application": APP_NAME,
            "Version": APP_VERSION,
            "Documents": total_documents,
            "Chunks": total_chunks
        }
    )

with right:

    render_info_card(
        title="AI Models",
        information={
            "Embedding": EMBEDDING_MODEL,
            "LLM": LLM_MODEL
        }
    )

# ----------------------------------------------------------
# Recent Documents
# ----------------------------------------------------------

st.subheader("📚 Recent Documents")

if not documents:

    st.info("No documents uploaded yet.")

else:

    for document in documents[-5:]:

        st.write(
            f"📄 **{document['document_name']}** "
            f"• {document['total_pages']} pages "
            f"• {document['total_chunks']} chunks"
        )

# ----------------------------------------------------------
# Backend Status
# ----------------------------------------------------------

st.subheader("⚙️ System Status")

render_status_badge(
    "Document Processing Ready",
    "success"
)

render_status_badge(
    "Knowledge Base Connected",
    "success"
)

render_status_badge(
    "RAG Pipeline Active",
    "success"
)

render_status_badge(
    "AI Chat Ready",
    "success"
)

# ----------------------------------------------------------
# Footer
# ----------------------------------------------------------

render_footer()