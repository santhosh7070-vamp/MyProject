import streamlit as st

st.title("🥗 Food Scanner AI")
st.markdown(
    "Scan a meal photo to identify the food and get an approximate "
    "nutrition breakdown from USDA FoodData Central."
)

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📤 Upload a Photo", use_container_width=True):
        st.switch_page("app_pages/upload.py")

with col2:
    if st.button("📷 Use Camera", use_container_width=True):
        st.switch_page("app_pages/camera.py")

with col3:
    if st.button("💬 Ask the Chatbot", use_container_width=True):
        st.switch_page("app_pages/chatbot.py")

st.divider()

st.subheader("How it works")

st.markdown(
    """
1. Upload a food photo or take one with your camera.
2. The vision model identifies the dish.
3. The app looks up nutrition values from USDA FoodData Central.
4. Review the calories, protein, carbs, and fat for each item.
"""
)

st.info(
    "Nutrition values are approximate estimates, not medical advice."
)