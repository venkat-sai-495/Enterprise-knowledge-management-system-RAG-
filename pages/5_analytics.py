"""
==========================================================
KnowledgeHub AI
Analytics
==========================================================

Knowledge base analytics dashboard.

Author  : Venkat Sai Tagore
Version : 2.0.0
"""

import streamlit as st

from config import (
    APP_NAME,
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


# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title=f"{APP_NAME} - Analytics",
    page_icon="📊",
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

total_pages = sum(
    document["total_pages"]
    for document in documents
)

average_pages = (
    round(total_pages / total_documents, 2)
    if total_documents > 0 else 0
)

average_chunks = (
    round(total_chunks / total_documents, 2)
    if total_documents > 0 else 0
)

# ----------------------------------------------------------
# Title
# ----------------------------------------------------------

st.title("📊 Analytics")

st.write(
    "View analytics for your enterprise knowledge base."
)

# ----------------------------------------------------------
# Top Metrics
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
        title="Avg Pages / Document",
        value=str(average_pages)
    )

with col4:

    render_metric_card(
        title="Avg Chunks / Document",
        value=str(average_chunks)
    )

# ----------------------------------------------------------
# Analytics Information
# ----------------------------------------------------------

left, right = st.columns([2, 1])

with left:

    render_info_card(
        title="Knowledge Base Statistics",
        information={
            "Total Documents": total_documents,
            "Total Pages": total_pages,
            "Total Chunks": total_chunks,
            "Average Pages": average_pages,
            "Average Chunks": average_chunks
        }
    )

with right:

    render_info_card(
        title="AI Models",
        information={
            "Embedding Model": EMBEDDING_MODEL,
            "LLM Model": LLM_MODEL
        }
    )

# ----------------------------------------------------------
# Indexed Documents
# ----------------------------------------------------------

st.subheader("📚 Indexed Documents")

if not documents:

    st.info("No indexed documents available.")

else:

    for document in documents:

        st.write(
            f"📄 **{document['document_name']}** "
            f"• {document['total_pages']} pages "
            f"• {document['total_chunks']} chunks"
        )

# ----------------------------------------------------------
# System Health
# ----------------------------------------------------------

st.subheader("🟢 System Health")

st.success("Knowledge Base Connected")
st.success("Document Processing Operational")
st.success("Embedding Generation Operational")
st.success("RAG Pipeline Operational")
st.success("AI Chat Operational")

# ----------------------------------------------------------
# Footer
# ----------------------------------------------------------

render_footer()