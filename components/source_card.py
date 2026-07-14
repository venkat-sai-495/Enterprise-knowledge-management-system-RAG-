"""
==========================================================
KnowledgeHub AI
Source Card Component
==========================================================

Enterprise source citation component.

Author  : Venkat Sai Tagore
Version : 3.0.0
"""

from typing import Dict

import streamlit as st


def render_source_card(source: Dict):
    """
    Render one grouped source.
    """

    pages = ", ".join(
        str(page)
        for page in source.get("pages", [])
    )

    st.markdown(
        f"""
<div style="
padding:12px;
margin-bottom:10px;
border:1px solid rgba(255,255,255,0.15);
border-radius:12px;
background:rgba(255,255,255,0.03);
">

<b>📄 {source['document_name']}</b><br><br>

📑 <b>Pages Referenced:</b> {pages}<br>

🧩 <b>Matching Sections:</b> {source['chunks']}

</div>
""",
        unsafe_allow_html=True
    )