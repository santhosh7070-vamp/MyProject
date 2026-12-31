import streamlit as st

from config import NUTRITION_API_KEY
from logo import logo_svg


def render_topbar(pages=None):
    cols = st.columns(
        [3.2, 1, 1.6, 1.6, 1.3, 1.7],
        vertical_alignment="center",
        gap="small",
    )

    with cols[0]:
        st.markdown(
            '<div style="display:flex;align-items:center;gap:0.6rem;">'
            f"{logo_svg(34)}"
            '<span style="font-weight:800;font-size:1.15rem;">Food Scanner AI</span>'
            "</div>",
            unsafe_allow_html=True,
        )

    if pages:
        for col, page in zip(cols[1:5], pages):
            with col:
                st.page_link(page, label=page.title, icon=page.icon)

    with cols[5]:
        st.toggle("🌙 Dark mode", value=True, key="dark_mode")

    if not NUTRITION_API_KEY:
        st.error("USDA_API_KEY is missing from your .env file.")


def narrow_page(max_width: int = 960):
    st.markdown(
        f"""
<style>
[data-testid="stMainBlockContainer"],
.block-container {{
    max-width: {max_width}px !important;
    margin-left: auto !important;
    margin-right: auto !important;
}}
</style>
""",
        unsafe_allow_html=True,
    )