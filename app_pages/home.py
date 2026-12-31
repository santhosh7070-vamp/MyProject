import streamlit as st

from food_data import CATEGORIES, get_image_src
from styles import render_hero


def food_card(title: str, src: str) -> str:
    return (
        '<div class="bento" style="padding:0;overflow:hidden;margin-bottom:.5rem;">'
        f'<img src="{src}" alt="{title}" loading="lazy" '
        'style="width:100%;height:210px;object-fit:cover;display:block;">'
        f'<div style="padding:.8rem 1.1rem;font-weight:700;">{title}</div>'
        "</div>"
    )


render_hero()
st.markdown('<div class="section-title">Explore food groups</div>', unsafe_allow_html=True)

names = list(CATEGORIES.keys())
for start in range(0, len(names), 3):
    cols = st.columns(3, gap="medium")
    for col, name in zip(cols, names[start:start + 3]):
        with col:
            st.markdown(food_card(name, get_image_src(name)), unsafe_allow_html=True)
            if st.button(f"{CATEGORIES[name]['icon']} View {name} details",
                         key=f"open_{name}", use_container_width=True):
                st.session_state.selected_category = name
                st.switch_page("app_pages/category.py")