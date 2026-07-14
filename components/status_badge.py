"""
==========================================================
KnowledgeHub AI
Status Badge Component
==========================================================

Reusable status badge component.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

import streamlit as st


STATUS_TYPES = {
    "success": st.success,
    "info": st.info,
    "warning": st.warning,
    "error": st.error
}


def render_status_badge(
    message: str,
    status: str = "info"
):
    """
    Render a status badge.

    Args:
        message: Status message.
        status: success, info,
                warning or error.
    """

    status = status.lower()

    if status not in STATUS_TYPES:
        status = "info"

    STATUS_TYPES[status](message)