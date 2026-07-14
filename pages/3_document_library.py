"""
==========================================================
KnowledgeHub AI
Document Library
==========================================================

View and manage indexed documents.

Author  : Venkat Sai Tagore
Version : 3.0.0
"""

import streamlit as st

from src.vector_store.knowledge_base import KnowledgeBase

from config import APP_NAME

from components.theme import load_theme
from components.header import render_header
from components.sidebar import render_sidebar
from components.footer import render_footer


# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title=f"{APP_NAME} - Document Library",
    page_icon="📚",
    layout="wide"
)

load_theme()

# ----------------------------------------------------------
# Layout
# ----------------------------------------------------------

render_sidebar()
render_header()

# ----------------------------------------------------------
# Title
# ----------------------------------------------------------

st.title("📚 Document Library")

st.write(
    "View and manage documents stored in the knowledge base."
)

# ----------------------------------------------------------
# Load Knowledge Base
# ----------------------------------------------------------

knowledge_base = KnowledgeBase()

documents = knowledge_base.list_documents()
#st.write(documents)

# ----------------------------------------------------------
# Display Documents
# ----------------------------------------------------------

if not documents:

    st.info("No documents found.")

else:

    st.success(
        f"{len(documents)} document(s) available."
    )

    for document in documents:

        with st.container(border=True):

            col1, col2, col3, col4 = st.columns(
                [5, 2, 2, 2]
            )

            with col1:

                st.subheader(
                    f"📄 {document['document_name']}"
                )

            with col2:

                st.metric(
                    "Pages",
                    document["total_pages"]
                )

            with col3:

                st.metric(
                    "Chunks",
                    document["total_chunks"]
                )

            with col4:

                if st.button(
                    "🗑 Delete",
                    key=document["document_id"],
                    use_container_width=True
                ):

                    knowledge_base.delete_document(
                        document_id=document["document_id"],
                        document_path=document["document_path"]
                    )

                    st.success(
                        f"{document['document_name']} deleted successfully."
                    )

                    st.rerun()

# ----------------------------------------------------------
# Footer
# ----------------------------------------------------------

render_footer()