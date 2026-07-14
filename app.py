"""
==========================================================
KnowledgeHub AI
Enterprise Knowledge Assistant

Main Application Entry Point

Author  : Venkat Sai Tagore
Version : 1.0.0
==========================================================
"""

import streamlit as st
print(">>>>>>>> ROOT APP.PY IS RUNNING <<<<<<<<")
import src.document_processing.document_processor as dp

st.write(dp.__file__)

from config import (
    APP_NAME,
    APP_VERSION,
    ENVIRONMENT
)

from components.theme import load_theme
from components.header import render_header
from components.sidebar import render_sidebar
from components.footer import render_footer
from components.info_card import render_info_card


# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title=APP_NAME,
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

load_theme()

# ----------------------------------------------------------
# Layout
# ----------------------------------------------------------

render_sidebar()

render_header()

# ----------------------------------------------------------
# Welcome
# ----------------------------------------------------------

st.title("🏠 Welcome")

st.write(
    """
Welcome to **KnowledgeHub AI**.

An Enterprise Knowledge Assistant powered by
Retrieval-Augmented Generation (RAG).

Use the navigation menu on the left to:

- 📂 Upload Documents
- 📚 Browse Document Library
- 💬 Chat with your Knowledge Base
- 📊 View Analytics
- ⚙️ Manage Settings
"""
)

# ----------------------------------------------------------
# Application Information
# ----------------------------------------------------------

render_info_card(
    title="Application Information",
    information={
        "Application": APP_NAME,
        "Version": APP_VERSION,
        "Environment": ENVIRONMENT
    }
)

# ----------------------------------------------------------
# Current Features
# ----------------------------------------------------------

st.subheader("Current Features")

st.success("✅ Enterprise Document Processing")

st.success("✅ Vector Database (ChromaDB)")

st.success("✅ Retrieval-Augmented Generation (RAG)")

st.success("✅ AI Chat Interface")

st.success("✅ Modern Streamlit Dashboard")

# ----------------------------------------------------------
# Getting Started
# ----------------------------------------------------------

st.subheader("Getting Started")

st.info(
    """
1. Upload one or more PDF documents.

2. Wait for indexing to complete.

3. Open **AI Chat**.

4. Ask questions about your documents.
"""
)

# ----------------------------------------------------------
# Footer
# ----------------------------------------------------------

render_footer()