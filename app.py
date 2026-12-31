import streamlit as st
from styles import set_background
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
    st.Page("app_pages/upload.py", title="Upload Photo", icon="📤"),
    st.Page("app_pages/camera.py", title="Camera", icon="📷"),
    st.Page("app_pages/chatbot.py", title="Chatbot", icon="💬"),
]
set_background()
page = st.navigation(pages)
page.run()