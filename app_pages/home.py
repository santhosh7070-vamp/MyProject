import base64
from pathlib import Path

import streamlit as st

from food_data import get_image_src

PER_ROW = 3
IMAGE_HEIGHT = 170
OVERLAY = 0.40
BASE_DIR = Path(__file__).resolve().parent.parent
BACKGROUND_IMAGE = BASE_DIR / "assets" / "background.jpg"


@st.cache_data(show_spinner=False)
def load_image_b64(path_str: str) -> str:
    return base64.b64encode(Path(path_str).read_bytes()).decode()


def set_background(path: Path, overlay: float = OVERLAY) -> None:
    if not path.exists():
        st.warning(f"Background image not found: {path}")
        return

    data = load_image_b64(str(path))
    mime = "png" if path.suffix.lower() == ".png" else "jpeg"

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image:
                linear-gradient(rgba(255,255,255,{overlay}), rgba(255,255,255,{overlay})),
                url("data:image/{mime};base64,{data}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


def apply_styles() -> None:
    st.markdown(
        f"""
        <style>
        .stApp, .stApp p, .stApp li, .stApp span, .stApp label,
        .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6,
        .stApp .stMarkdown {{
            color: #000000 !important;
        }}
        div[data-testid="stCaptionContainer"],
        div[data-testid="stCaptionContainer"] p {{
            color: #000000 !important;
            opacity: 1 !important;
        }}
        div[data-testid="stCaptionContainer"] {{
            min-height: 42px;
        }}
        [data-testid="stImage"] img {{
            height: {IMAGE_HEIGHT}px;
            width: 100%;
            object-fit: cover;
            border-radius: 12px;
        }}
        [data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: rgba(255,255,255,0.95);
            border-radius: 14px;
            padding: 8px;
        }}
        div[data-testid="stButton"] button {{
            width: 100%;
        }}
        div[data-testid="stButton"] button p {{
            color: #000000 !important;
        }}
        .title-panel {{
            background-color: rgba(255,255,255,0.85);
            border-radius: 14px;
            padding: 12px 20px;
            margin-bottom: 12px;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


CATEGORIES = [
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
        "items": [
            "Mango shake", "Chocolate shake", "Banana shake",
            "Vanilla shake", "Oreo shake", "Cold coffee",
        ],
    },
]


@st.cache_data(show_spinner=False, ttl=3600)
def resolve_image(label: str, key: str):
    for name in (label, key, label.lower(), label.title(), label.replace("-", " ")):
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
        src = resolve_image(info["label"], info["key"])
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

        if st.button("View details", key=f"details_{info['key']}"):
            show_details(info)


set_background(BACKGROUND_IMAGE)
apply_styles()

st.markdown(
    "<div class='title-panel'>"
    "<h1 style='margin:0'>🥗 Food Scanner AI</h1>"
    "<p style='margin:4px 0 0 0'>Browse a food category and tap View details.</p>"
    "</div>",
    unsafe_allow_html=True,
)

for start in range(0, len(CATEGORIES), PER_ROW):
    cols = st.columns(PER_ROW, gap="medium")
    for col, info in zip(cols, CATEGORIES[start:start + PER_ROW]):
        with col:
            render_card(info)