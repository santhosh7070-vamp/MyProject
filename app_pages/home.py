import streamlit as st

from food_data import get_image_src

CATEGORY_ORDER = [
    {
        "key": "vegetables",
        "label": "Vegetables",
        "emoji": "🥦",
        "description": "Leafy greens, roots, and everyday cooking vegetables.",
        "items": ["Broccoli", "Carrot", "Spinach", "Tomato", "Beans", "Cabbage"],
    },
    {
        "key": "fruits",
        "label": "Fruits",
        "emoji": "🍎",
        "description": "Fresh fruits rich in fiber, vitamins, and natural sugars.",
        "items": ["Apple", "Banana", "Orange", "Grapes", "Mango", "Papaya"],
    },
    {
        "key": "non-veg",
        "label": "Non-Veg",
        "emoji": "🍗",
        "description": "Protein-rich meats, fish, and eggs.",
        "items": ["Chicken", "Fish", "Egg", "Mutton", "Prawns", "Turkey"],
    },
    {
        "key": "veg",
        "label": "Veg",
        "emoji": "🍛",
        "description": "Vegetarian meals and protein sources.",
        "items": ["Paneer", "Dal", "Rice", "Chapati", "Rajma", "Curd"],
    },
    {
        "key": "nuts",
        "label": "Nuts",
        "emoji": "🥜",
        "description": "Healthy fats, protein, and crunchy snacks.",
        "items": ["Almonds", "Cashews", "Walnuts", "Peanuts", "Pistachios", "Dates"],
    },
    {
        "key": "shake",
        "label": "Shake",
        "emoji": "🥤",
        "description": "Blended drinks for a quick energy boost.",
        "items": ["Mango shake", "Chocolate shake", "Banana shake", "Vanilla shake", "Oreo shake", "Cold coffee"],
    },
]

if "selected_category" not in st.session_state:
    st.session_state.selected_category = None


def resolve_image(info: dict):
    """Try the names food_data may use for this category."""
    candidates = [
        info["label"],
        info["key"],
        info["label"].lower(),
        info["label"].upper(),
        info["label"].title(),
        info["label"].replace("-", " "),
        info["label"].replace(" ", ""),
    ]
    for name in candidates:
        try:
            src = get_image_src(name)
            if src:
                return src
        except Exception:
            continue
    return None


def render_card(info: dict) -> None:
    src = resolve_image(info)
    if src:
        st.image(src, use_container_width=True)
    else:
        st.markdown(
            f"<div style='font-size:90px;text-align:center'>{info['emoji']}</div>",
            unsafe_allow_html=True,
        )

    st.markdown(f"### {info['emoji']} {info['label']}")
    st.caption(info["description"])

    if st.button("View details", key=f"details_{info['key']}", use_container_width=True):
        st.session_state.selected_category = info["key"]


st.title("🥗 Food Scanner AI")
st.markdown("Browse a food category and tap View details to see common items.")
st.divider()

for row_start in range(0, len(CATEGORY_ORDER), 3):
    cols = st.columns(3)
    for col, info in zip(cols, CATEGORY_ORDER[row_start:row_start + 3]):
        with col:
            render_card(info)

selected = st.session_state.selected_category
if selected:
    info = next(item for item in CATEGORY_ORDER if item["key"] == selected)
    st.divider()
    st.subheader(f"{info['emoji']} {info['label']} — details")
    st.write(info["description"])
    st.markdown("**Common items:**")
    st.markdown("\n".join(f"- {item}" for item in info["items"]))
    st.caption("Nutrition values are approximate estimates, not medical advice.")
    if st.button("Close details", use_container_width=True):
        st.session_state.selected_category = None
        st.rerun()