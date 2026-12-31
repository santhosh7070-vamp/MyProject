import pandas as pd
import streamlit as st

from food_data import CATEGORIES, get_image_src
from layout import narrow_page
from nutrition import get_nutrition

narrow_page(1100)


@st.cache_data(show_spinner=False, ttl=3600)
def load_rows(items: tuple) -> list:
    return [get_nutrition(item, 100) for item in items]


name = st.session_state.get("selected_category")

if name not in CATEGORIES:
    st.info("Pick a food group on the Home page first.")
    st.page_link("app_pages/home.py", label="Go to Home", icon="🏠")
    st.stop()

info = CATEGORIES[name]

st.page_link("app_pages/home.py", label="Back to Home", icon="⬅️")

img_col, text_col = st.columns([1, 1.2], gap="large", vertical_alignment="center")

with img_col:
    st.markdown(
        f'<img src="{get_image_src(name)}" alt="{name}" '
        'style="width:100%;height:340px;object-fit:cover;border-radius:20px;">',
        unsafe_allow_html=True,
    )

with text_col:
    st.markdown(f"# {info['icon']} {name}")
    st.markdown(f"**{info['tagline']}**")
    st.write(info["about"])

st.markdown("### ✅ Benefits")
for point in info["benefits"]:
    st.markdown(f"- {point}")

st.markdown("### 📊 Nutrition per 100 g")
with st.spinner("Loading nutrition data..."):
    rows = load_rows(tuple(info["items"]))

frame = pd.DataFrame(rows).drop(columns=["grams", "source"], errors="ignore")
frame["name"] = frame["name"].str.title()
frame = frame.rename(columns={
    "name": "Food",
    "calories": "Calories",
    "protein_g": "Protein (g)",
    "fat_total_g": "Fat (g)",
    "carbohydrates_total_g": "Carbs (g)",
})

if frame["Calories"].sum() == 0:
    st.warning("Nutrition data could not be loaded. Check your API key and internet connection.")
else:
    st.dataframe(frame, hide_index=True, use_container_width=True)
    st.caption("Values come from USDA FoodData Central, or built-in reference values when the API is unavailable.")

    st.markdown("#### 🔥 Calories compared")
    st.bar_chart(frame.set_index("Food")["Calories"])

    st.markdown("### 🧮 Portion calculator")
    left, right = st.columns([2, 1])
    choice = left.selectbox("Choose a food", frame["Food"].tolist())
    grams = right.number_input("Grams", min_value=10, max_value=1000, value=100, step=10)

    row = frame[frame["Food"] == choice].iloc[0]
    factor = grams / 100
    metrics = st.columns(4)
    for col, label in zip(metrics, ["Calories", "Protein (g)", "Fat (g)", "Carbs (g)"]):
        col.metric(label, round(float(row[label]) * factor, 1))

st.markdown("### 💡 Tips")
for tip in info["tips"]:
    st.markdown(f"- {tip}")

st.caption("Values are approximate. For education only, not medical advice.")