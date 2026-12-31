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
    st.Page("scanner_page.py", title="Scanner", icon="🔍"),
    st.Page("app_pages/upload.py", title="Upload Image", icon="📤"),
    st.Page("app_pages/camera.py", title="Camera", icon="📷"),
    st.Page("app_pages/category.py", title="Categories", icon="🍎"),
    st.Page("app_pages/chatbot.py", title="Chatbot", icon="💬"),
]

page = st.navigation(pages)
page.run()