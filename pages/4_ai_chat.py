"""
==========================================================
KnowledgeHub AI
AI Chat
==========================================================

Chat with your enterprise knowledge base.

Author  : Venkat Sai Tagore
Version : 2.0.0
"""

import streamlit as st

from config import APP_NAME

from src.rag.chat_service import ChatService

from components.theme import load_theme
from components.header import render_header
from components.sidebar import render_sidebar
from components.footer import render_footer
from components.chat_message import (
    render_user_message,
    render_assistant_message
)
from components.source_card import render_source_card


# ----------------------------------------------------------
# Helper
# ----------------------------------------------------------

def group_sources(sources):
    """
    Group retrieved chunks by document.
    """

    grouped = {}

    for source in sources:

        document = source.get(
            "document_name",
            "Unknown"
        )

        if document not in grouped:

            grouped[document] = {
                "document_name": document,
                "pages": set(),
                "chunks": 0
            }

        page = source.get("page_number")

        if page is not None:
            grouped[document]["pages"].add(page)

        grouped[document]["chunks"] += 1

    results = []

    for item in grouped.values():

        results.append(
            {
                "document_name": item["document_name"],
                "pages": sorted(item["pages"]),
                "chunks": item["chunks"]
            }
        )

    return results


# ----------------------------------------------------------
# Page Configuration
# ----------------------------------------------------------

st.set_page_config(
    page_title=f"{APP_NAME} - AI Chat",
    page_icon="💬",
    layout="wide"
)

load_theme()

render_sidebar()
render_header()

chat_service = ChatService()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ----------------------------------------------------------
# Title
# ----------------------------------------------------------

st.title("💬 AI Chat")

st.write(
    "Ask questions about the documents in your knowledge base."
)

# ----------------------------------------------------------
# Previous Messages
# ----------------------------------------------------------

for message in st.session_state.chat_history:

    if message["role"] == "user":

        render_user_message(
            message["content"]
        )

    else:

        render_assistant_message(
            message["content"]
        )

        if message.get("sources"):

            grouped_sources = group_sources(
                message["sources"]
            )

            st.markdown(
                f"### 📚 Sources ({len(grouped_sources)} Document{'s' if len(grouped_sources) != 1 else ''})"
            )

            for source in grouped_sources:

                render_source_card(source)

# ----------------------------------------------------------
# Chat Input
# ----------------------------------------------------------

question = st.chat_input(
    "Ask anything..."
)

if question:

    render_user_message(question)

    st.session_state.chat_history.append(
        {
            "role": "user",
            "content": question
        }
    )

    with st.spinner(
        "Searching knowledge base..."
    ):

        response = chat_service.ask(question)

    answer = response.get(
        "answer",
        ""
    )

    sources = response.get(
        "sources",
        []
    )

    render_assistant_message(answer)

    if sources:

        grouped_sources = group_sources(
            sources
        )

        st.markdown(
            f"### 📚 Sources ({len(grouped_sources)} Document{'s' if len(grouped_sources) != 1 else ''})"
        )

        for source in grouped_sources:

            render_source_card(source)

    st.session_state.chat_history.append(
        {
            "role": "assistant",
            "content": answer,
            "sources": sources
        }
    )

# ----------------------------------------------------------
# Footer
# ----------------------------------------------------------

render_footer()