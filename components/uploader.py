"""
==========================================================
KnowledgeHub AI
Uploader Component
==========================================================

Reusable document uploader.

Responsible for:

- Uploading PDF documents
- Processing documents
- Indexing into the Knowledge Base
- Displaying upload status

Author  : Venkat Sai Tagore
Version : 1.2.0
"""

import streamlit as st

from src.document_processing.document_loader import DocumentLoader
from src.document_processing.document_processor import DocumentProcessor
from src.vector_store.knowledge_base import KnowledgeBase


def render_uploader():
    """
    Render the document uploader.
    """

    st.subheader("📂 Upload Documents")

    uploaded_files = st.file_uploader(
        "Choose PDF document(s)",
        type=["pdf"],
        accept_multiple_files=True
    )

    if not uploaded_files:
        return

    st.info(f"Selected {len(uploaded_files)} document(s).")

    if st.button("Process Documents", use_container_width=True):

        loader = DocumentLoader()
        processor = DocumentProcessor()
        knowledge_base = KnowledgeBase()

        success_count = 0

        for uploaded_file in uploaded_files:

            try:

                with st.spinner(
                    f"Processing {uploaded_file.name}..."
                ):

                    document_info = loader.save(
                        uploaded_file
                    )

                    processed_document = processor.process(
                        document_info
                    )

                    knowledge_base.add_document(
                        processed_document
                    )

                success_count += 1

                st.success(
                    f"✅ {processed_document['document_name']} indexed successfully."
                )

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Pages",
                        processed_document["total_pages"]
                    )

                with col2:
                    st.metric(
                        "Chunks",
                        processed_document["total_chunks"]
                    )

            except ValueError as error:

                st.warning("⚠️ Unable to Process Document")

                st.info(str(error))

                continue

            except Exception as error:

                st.error(
                    f"❌ An unexpected error occurred while processing "
                    f"'{uploaded_file.name}'."
                )

                st.info(str(error))

                continue

        st.success(
            f"Successfully indexed {success_count} of {len(uploaded_files)} document(s)."
        )