import os
import base64

import streamlit as st

from styles import render_hero

FOOD_DIR = "assets/food"

# (title, local filename, fallback web image)
CATEGORIES = [
    (
        "Vegetables",
        "vegetables.jpg",
        "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/6b92b94f-d0dc-5069-999e-7510b2ba8afb/e0768043-f16d-5667-a3cd-c51a212d68ac.jpg",
    ),
    (
        "Fruits",
        "fruits.jpg",
        "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/1df0c86e-9e12-5fb1-936b-f6aa4429d80f/c7c301e6-fde2-5f81-aa42-1c3a30c8e606.jpg",
    ),
    (
        "Non-Veg",
        "non-veg.jpg",
        "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/f9eb8e96-51db-5cdd-8524-551f85ddba12/aea87596-f96d-554b-b6b6-3f49ba6ea7ca.jpg",
    ),
    (
        "Veg",
        "veg.jpg",
        "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/23af616c-6e55-5f68-bd73-fa965348f329/357b6ab9-6a56-5425-b06a-023829db5395.jpg",
    ),
    (
        "Dry Fruits",
        "dry-fruits.jpg",
        "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/662cb9fc-74a6-58b5-8b59-c7fd19e0368f/a5497250-f266-5339-a1d9-bf9822fcfd3c.jpg",
    ),
    (
        "Shake",
        "shake.jpg",
        "https://d2u1z1lopyfwlx.cloudfront.net/thumbnails/181af69d-03ef-5117-b404-dfe218eeb151/c0ae66fe-c9b9-5fad-860f-d68b1dff522e.jpg",
    ),
]


@st.cache_data(show_spinner=False)
def load_category_images():
    """Use assets/food/<name> when it exists, otherwise the web fallback."""
    items = []
    for title, filename, fallback_url in CATEGORIES:
        src = fallback_url
        for ext in (".jpg", ".jpeg", ".png", ".webp"):
            path = os.path.join(FOOD_DIR, os.path.splitext(filename)[0] + ext)
            if os.path.exists(path):
                mime = "jpeg" if ext in (".jpg", ".jpeg") else ext.lstrip(".")
                with open(path, "rb") as f:
                    b64 = base64.b64encode(f.read()).decode()
                src = f"data:image/{mime};base64,{b64}"
                break
        items.append((title, src))
    return items


def food_card(title: str, src: str) -> str:
    return (
        '<div class="bento" style="padding:0;overflow:hidden;margin-bottom:1rem;">'
        f'<img src="{src}" alt="{title}" loading="lazy" '
        'style="width:100%;height:210px;object-fit:cover;display:block;">'
        f'<div style="padding:0.8rem 1.1rem;font-weight:700;">{title}</div>'
        "</div>"
    )


def render_home():
    render_hero()

    st.markdown(
        '<div class="section-title"> Explore food groups</div>',
        unsafe_allow_html=True,
    )

    items = load_category_images()
    for start in range(0, len(items), 3):
        cols = st.columns(3, gap="medium")
        for col, (title, src) in zip(cols, items[start:start + 3]):
            col.markdown(food_card(title, src), unsafe_allow_html=True)