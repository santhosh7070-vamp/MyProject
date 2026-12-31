import streamlit as st

from config import missing_keys

st.set_page_config(
    page_title="Food Scanner AI",
    page_icon="🥗",
    layout="wide",
)

missing = missing_keys()
if missing:
    st.error(f"Missing API keys: {', '.join(missing)}")
    st.stop()

pages = [
    st.Page("app_pages/home.py", title="Home", icon="🏠"),
    st.Page("app_pages/scanner_page.py", title="Scanner", icon="📷"),
    st.Page("app_pages/category.py", title="Categories", icon="🍎"),
]

page = st.navigation(pages)
page.run()