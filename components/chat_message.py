"""
==========================================================
KnowledgeHub AI
Chat Message Component
==========================================================

Reusable chat message component.

Responsible for:

- Displaying user messages
- Displaying AI messages
- Displaying citations

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

from typing import List, Dict
from components.source_card import render_source_card
import streamlit as st


# ---------------------------------------------------------
# User Message
# ---------------------------------------------------------

def render_user_message(
    message: str
):
    """
    Render a user chat message.
    """

    with st.chat_message("user"):

        st.write(message)


# ---------------------------------------------------------
# Assistant Message
# ---------------------------------------------------------

def render_assistant_message(
    message: str
):
    """
    Render an AI assistant message.
    """

    with st.chat_message("assistant"):

        st.write(message)


# ---------------------------------------------------------
# Source Citations
# ---------------------------------------------------------

def render_sources(
    sources: List[Dict]
):
    """
    Render retrieved source citations.
    """

    if not sources:
        return

    with st.expander("📚 Sources", expanded=False):

        for source in sources:

            render_source_card(source)