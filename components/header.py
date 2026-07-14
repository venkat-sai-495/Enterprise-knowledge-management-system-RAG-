"""
==========================================================
KnowledgeHub AI
Header Component
==========================================================
"""

from pathlib import Path

import streamlit as st

from config import (
    APP_NAME,
    APP_VERSION
)


def render_header():

    col1, col2 = st.columns([1, 8])

    with col1:

        logo_path = Path("assets/logo.png")

        if logo_path.exists():
            st.image(str(logo_path), width=70)

    with col2:

        st.title(APP_NAME)

        st.caption(
            "Enterprise AI Knowledge Management Platform"
        )

    st.divider()