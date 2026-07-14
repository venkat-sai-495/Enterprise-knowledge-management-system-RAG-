"""
==========================================================
KnowledgeHub AI
Info Card Component
==========================================================

Reusable information card.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

import streamlit as st


def render_info_card(
    title: str,
    information: dict
):
    """
    Render an information card.

    Args:
        title: Card title.
        information: Dictionary containing
                     key-value information.
    """

    with st.container(border=True):

        st.subheader(title)

        for key, value in information.items():

            st.write(f"**{key}:** {value}")