import streamlit as st

from food_data import get_image_src

PER_ROW = 3          # change to 6 for one row
IMAGE_HEIGHT = 170   # pixels

CATEGORY_ORDER = [
    {"key": "vegetables", "label": "Vegetables", "emoji": "🥦",
     "description": "Greens, roots, and cooking vegetables.",
     "items": ["Broccoli", "Carrot", "Spinach", "Tomato", "Beans", "Cabbage"]},
    {"key": "fruits", "label": "Fruits", "emoji": "🍎",
     "description": "Fresh fruits with fiber and vitamins.",
     "items": ["Apple", "Banana", "Orange", "Grapes", "Mango", "Papaya"]},
    {"key": "non-veg", "label": "Non-Veg", "emoji": "🍗",
     "description": "Protein-rich meats, fish, and eggs.",
     "items": ["Chicken", "Fish", "Egg", "Mutton", "Prawns", "Turkey"]},
    {"key": "veg", "label": "Veg", "emoji": "🍛",
     "description": "Vegetarian meals and protein sources.",
     "items": ["Paneer", "Dal", "Rice", "Chapati", "Rajma", "Curd"]},
    {"key": "nuts", "label": "Nuts", "emoji": "🥜",
     "description": "Healthy fats and crunchy snacks.",
     "items": ["Almonds", "Cashews", "Walnuts", "Peanuts", "Pistachios", "Dates"]},
    {"key": "shake", "label": "Shake", "emoji": "🥤",
     "description": "Blended drinks for a quick boost.",
     "items": ["Mango shake", "Chocolate shake", "Banana shake", "Vanilla shake", "Oreo shake", "Cold coffee"]},
]

st.markdown(
    f"""
    <style>
    [data-testid="stImage"] img {{
        height: {IMAGE_HEIGHT}px;
        width: 100%;
        object-fit: cover;
        border-radius: 12px;
    }}
    [data-testid="stVerticalBlockBorderWrapper"] {{
        height: 100%;
    }}
    div[data-testid="stCaptionContainer"] {{
        min-height: 42px;
    }}
    div[data-testid="stButton"] button {{
        width: 100%;
    }}
    </style>
    """,
    unsafe_allow_html=True,
)


def resolve_image(info: dict):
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


@st.dialog("Category details", width="large")
def show_details(info: dict) -> None:
    st.subheader(f"{info['emoji']} {info['label']}")
    st.write(info["description"])
    st.markdown("**Common items:**")
    st.markdown("\n".join(f"- {item}" for item in info["items"]))
    st.caption("Nutrition values are approximate estimates, not medical advice.")


def render_card(info: dict) -> None:
    with st.container(border=True):
        src = resolve_image(info)
        if src:
            st.image(src, use_container_width=True)
        else:
            st.markdown(
                f"<div style='height:{IMAGE_HEIGHT}px;display:flex;"
                f"align-items:center;justify-content:center;font-size:72px'>"
                f"{info['emoji']}</div>",
                unsafe_allow_html=True,
            )

        st.markdown(f"**{info['emoji']} {info['label']}**")
        st.caption(info["description"])

        if st.button("View details", key=f"details_{info['key']}", use_container_width=True):
            show_details(info)


st.title("🥗 Food Scanner AI")
st.markdown("Browse a food category and tap View details.")
st.divider()

for row_start in range(0, len(CATEGORY_ORDER), PER_ROW):
    cols = st.columns(PER_ROW, gap="medium")
    for col, info in zip(cols, CATEGORY_ORDER[row_start:row_start + PER_ROW]):
        with col:
            render_card(info)