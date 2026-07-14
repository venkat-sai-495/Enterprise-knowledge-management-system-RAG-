"""
==========================================================
KnowledgeHub AI
Footer Component
==========================================================

Reusable application footer.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

import streamlit as st

from config import (
    APP_NAME,
    APP_VERSION
)


def render_footer():
    """
    Render the application footer.
    """

    st.divider()

    col1, col2 = st.columns([3, 1])

    with col1:

        st.caption(
            f"{APP_NAME} | Version {APP_VERSION}"
        )

    with col2:

        st.caption("Built with ❤️ using Streamlit")