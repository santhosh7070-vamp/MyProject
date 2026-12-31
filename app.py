import streamlit as st

from layout import render_topbar
from styles import inject_styles

st.set_page_config(
    page_title="Food Scanner AI",
    page_icon="🥗",
    layout="wide",
    initial_sidebar_state="collapsed",
)

pages = [
    st.Page("app_pages/home.py", title="Home", icon="🏠", default=True),
    st.Page("app_pages/upload.py", title="Upload Photo", icon="📤"),
    st.Page("app_pages/camera.py", title="Use Camera", icon="📷"),
    st.Page("app_pages/chatbot.py", title="Chatbot", icon="💬"),
    st.Page("app_pages/category.py", title="Food Details", icon="🍽️"),
]

current = st.navigation(pages, position="hidden")

render_topbar(pages)
inject_styles()

current.run()