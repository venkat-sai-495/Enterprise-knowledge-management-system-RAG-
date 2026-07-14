"""
==========================================================
KnowledgeHub AI
Metric Card Component
==========================================================

Reusable metric card.

Author  : Venkat Sai Tagore
Version : 1.0.0
"""

import streamlit as st


def render_metric_card(
    title: str,
    value,
    delta: str | None = None,
    help_text: str | None = None
):
    """
    Render a reusable metric card.

    Args:
        title: Metric title.
        value: Metric value.
        delta: Optional delta value.
        help_text: Optional tooltip.
    """

    st.metric(
        label=title,
        value=value,
        delta=delta,
        help=help_text
    )