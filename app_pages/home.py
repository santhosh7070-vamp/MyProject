import base64
from pathlib import Path

import streamlit as st

from food_data import get_image_src

PER_ROW = 3
IMAGE_HEIGHT = 170
BACKGROUND_IMAGE = "assets/background.jpg"

BASE_DIR = Path(__file__).resolve().parent.parent
BACKGROUND_IMAGE = BASE_DIR / "assets" / "background.jpg"


def set_background(image_path) -> None:
    path = Path(image_path)
    if not path.exists():
        st.warning(f"Background image not found: {path}")
        return


def set_background(image_path: str) -> None:
    path = Path(image_path)
    if not path.exists():
        return

    data = base64.b64encode(path.read_bytes()).decode()
    suffix = "png" if path.suffix.lower() == ".png" else "jpeg"

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image:
                linear-gradient(rgba(255, 255, 255, 0.65), rgba(255, 255, 255, 0.65)),,
                url("data:image/{suffix};base64,{data}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


st.markdown(
    f"""
    <style>
    .stApp,
    .stApp p,
    .stApp li,
    .stApp span,
    .stApp label,
    .stApp h1,
    .stApp h2,
    .stApp h3,
    .stApp h4,
    .stApp h5,
    .stApp h6,
    .stApp .stMarkdown {{
        color: #111827 !important;
    }}

    div[data-testid="stButton"] button p {{
        color: #111827 !important;
    }}

    div[data-testid="stCaptionContainer"] p {{
        color: #4b5563 !important;
    }}

    [data-testid="stImage"] img {{
        height: {IMAGE_HEIGHT}px;
        width: 100%;
        object-fit: cover;
        border-radius: 12px;
    }}

    [data-testid="stVerticalBlockBorderWrapper"] {{
        background-color: rgba(255, 255, 255, 0.95);
        border-radius: 14px;
        padding: 8px;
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

set_background(BACKGROUND_IMAGE)

CATEGORY_ORDER = [
    {
        "key": "vegetables",
        "label": "Vegetables",
        "emoji": "🥦",
        "description": "Greens, roots, and cooking vegetables.",
        "items": ["Broccoli", "Carrot", "Spinach", "Tomato", "Beans", "Cabbage"],
    },
    {
        "key": "fruits",
        "label": "Fruits",
        "emoji": "🍎",
        "description": "Fresh fruits with fiber and vitamins.",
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
        "description": "Healthy fats and crunchy snacks.",
        "items": ["Almonds", "Cashews", "Walnuts", "Peanuts", "Pistachios", "Dates"],
    },
    {
        "key": "shake",
        "label": "Shake",
        "emoji": "🥤",
        "description": "Blended drinks for a quick boost.",
        "items": ["Mango shake", "Chocolate shake", "Banana shake", "Vanilla shake", "Oreo shake", "Cold coffee"],
    },
]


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