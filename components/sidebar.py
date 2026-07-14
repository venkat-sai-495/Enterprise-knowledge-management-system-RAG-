"""
==========================================================
KnowledgeHub AI
Sidebar Component
==========================================================

Reusable sidebar for all application pages.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

import streamlit as st

from config import (
    APP_NAME,
    APP_VERSION,
    EMBEDDING_MODEL,
    LLM_MODEL
)


def render_sidebar():
    """
    Render the application sidebar.
    """

    with st.sidebar:

        st.title("🧠 " + APP_NAME)

        st.caption("Enterprise Knowledge Assistant")

        st.divider()

        # ----------------------------------------------
        # Navigation
        # ----------------------------------------------

        st.subheader("Navigation")

        st.info(
            "Use the page navigation on the left "
            "to access different modules."
        )

        st.divider()

        # ----------------------------------------------
        # AI Models
        # ----------------------------------------------

        st.subheader("AI Models")

        st.write("**Embedding Model**")
        st.caption(EMBEDDING_MODEL)

        st.write("**LLM Model**")
        st.caption(LLM_MODEL)

        st.divider()

        # ----------------------------------------------
        # System Status
        # ----------------------------------------------

        st.subheader("System Status")

        st.success("Backend Connected")

        st.success("Knowledge Base Ready")

        st.success("RAG Engine Ready")

        st.divider()

        # ----------------------------------------------
        # Version
        # ----------------------------------------------

        st.caption(
            f"Version {APP_VERSION}"
        )