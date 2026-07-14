"""
==========================================================
KnowledgeHub AI
Upload Documents
==========================================================

Upload PDF documents to the enterprise knowledge base.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

import streamlit as st

from config import APP_NAME

from components.theme import load_theme
from components.header import render_header
from components.sidebar import render_sidebar
from components.footer import render_footer
from components.uploader import render_uploader


# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title=f"{APP_NAME} - Upload Documents",
    page_icon="📂",
    layout="wide"
)

load_theme()

# ----------------------------------------------------------
# Layout
# ----------------------------------------------------------

render_sidebar()

render_header()

# ----------------------------------------------------------
# Page Title
# ----------------------------------------------------------

st.title("📂 Upload Documents")

st.write(
    """
Upload one or more PDF documents to your knowledge base.

After processing, the documents will be indexed and
available for AI-powered semantic search.
"""
)

# ----------------------------------------------------------
# Upload Component
# ----------------------------------------------------------

render_uploader()

# ----------------------------------------------------------
# Footer
# ----------------------------------------------------------

render_footer()