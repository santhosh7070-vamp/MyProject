import streamlit as st

from food_data import get_image_src

CATEGORIES = {
    "vegetables": {
        "label": "Vegetables",
        "emoji": "🥦",
        "description": "Leafy greens, roots, and everyday cooking vegetables.",
        "items": ["Broccoli", "Carrot", "Spinach", "Tomato", "Beans", "Cabbage"],
    },
    "fruits": {
        "label": "Fruits",
        "emoji": "🍎",
        "description": "Fresh fruits rich in fiber, vitamins, and natural sugars.",
        "items": ["Apple", "Banana", "Orange", "Grapes", "Mango", "Papaya"],
    },
    "non-veg": {
        "label": "Non-Veg",
        "emoji": "🍗",
        "description": "Protein-rich meats, fish, and eggs.",
        "items": ["Chicken", "Fish", "Egg", "Mutton", "Prawns", "Turkey"],
    },
    "veg": {
        "label": "Veg",
        "emoji": "🍛",
        "description": "Vegetarian meals and protein sources.",
        "items": ["Paneer", "Dal", "Rice", "Chapati", "Rajma", "Curd"],
    },
    "nuts": {
        "label": "Nuts",
        "emoji": "🥜",
        "description": "Healthy fats, protein, and crunchy snacks.",
        "items": ["Almonds", "Cashews", "Walnuts", "Peanuts", "Pistachios", "Dates"],
    },
    "shake": {
        "label": "Shake",
        "emoji": "🥤",
        "description": "Blended drinks for a quick energy boost.",
        "items": ["Mango shake", "Chocolate shake", "Banana shake", "Vanilla shake", "Oreo shake", "Cold coffee"],
    },
}

if "selected_category" not in st.session_state:
    st.session_state.selected_category = None


def render_card(key: str, info: dict) -> None:
    st.image(get_image_src(key), use_container_width=True)
    st.markdown(f"### {info['emoji']} {info['label']}")
    st.caption(info["description"])
    if st.button("View details", key=f"details_{key}", use_container_width=True):
        st.session_state.selected_category = key


st.title("🥗 Food Scanner AI")
st.markdown(
    "Browse a food category, or scan your own meal to get an approximate "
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
st.subheader("Browse by category")

keys = list(CATEGORIES.keys())
for row_start in range(0, len(keys), 3):
    cols = st.columns(3)
    for col, key in zip(cols, keys[row_start:row_start + 3]):
        with col:
            render_card(key, CATEGORIES[key])

selected = st.session_state.selected_category
if selected:
    info = CATEGORIES[selected]
    st.divider()
    st.subheader(f"{info['emoji']} {info['label']} — details")
    st.write(info["description"])
    st.markdown("**Common items:**")
    st.markdown("\n".join(f"- {item}" for item in info["items"]))
    st.caption("Nutrition values are approximate estimates, not medical advice.")
    if st.button("Close details", use_container_width=True):
        st.session_state.selected_category = None
        st.rerun()