import pandas as pd
import streamlit as st
from PIL import Image

from nutrition import get_nutrition

from vision import detect_food


@st.cache_data(show_spinner=False, ttl=600)
def _per_100g(name: str) -> dict:
    return get_nutrition(name, 100)


def _clear_scan():
    st.session_state.detected = []
    st.session_state.scan_id = 0


def _enter_scan_page(page_name: str):
    if st.session_state.get("scan_page") != page_name:
        st.session_state.scan_page = page_name
        st.session_state.upload_name = None
        _clear_scan()


def _analyze(image: Image.Image):
    try:
        with st.spinner("Detecting food..."):
            foods = detect_food(image)
    except Exception as exc:
        st.error(f"Detection failed: {exc}")
        _clear_scan()
        return

    st.session_state.detected = foods
    st.session_state.scan_id = st.session_state.get("scan_id", 0) + 1


def _render_results():
    foods = st.session_state.get("detected")
    if not foods:
        return

    scan_id = st.session_state.get("scan_id", 0)
    names = [food["name"] for food in foods]

    st.markdown("### 🔎 Analysis")

    if len(names) > 1:
        choice = st.selectbox("Detected food", names, key=f"pick_{scan_id}")
    else:
        choice = names[0]
        st.markdown(f"**Detected food:** {choice.title()}")

    name = choice

    detected_grams = next(f["grams"] for f in foods if f["name"] == choice)
    grams = st.number_input(
        "Portion (grams)",
        min_value=10,
        max_value=2000,
        value=min(max(int(detected_grams), 10), 2000),
        step=10,
        key=f"grams_{scan_id}_{choice}",
    )

    base = _per_100g(name)
    factor = grams / 100.0

    protein = round(base["protein_g"] * factor, 1)
    carbs = round(base["carbohydrates_total_g"] * factor, 1)
    fat = round(base["fat_total_g"] * factor, 1)
    calories = round(base["calories"] * factor, 1)

    if calories == 0 and protein == 0 and carbs == 0 and fat == 0:
        st.warning(f"No nutrition data found for '{name}'. Try another photo.")
        return

    st.markdown(f"### {name.title()} · {grams} g")
    cols = st.columns(4)
    cols[0].metric("🥩 Protein", f"{protein} g")
    cols[1].metric("🍞 Carbs", f"{carbs} g")
    cols[2].metric("🧈 Fat", f"{fat} g")
    cols[3].metric("🔥 Calories", f"{calories}")

    chart = pd.DataFrame(
        {"Grams": [protein, carbs, fat]},
        index=["Protein", "Carbs", "Fat"],
    )
    st.bar_chart(chart)

    st.caption(
        f"Per 100 g: protein {base['protein_g']} g, carbs "
        f"{base['carbohydrates_total_g']} g, fat {base['fat_total_g']} g, "
        f"{base['calories']} kcal. Source: {base.get('source', 'not found')}. "
        "Estimates only, not medical advice."
    )

    st.session_state.scan_context = (
        f"Food: {name}, portion: {grams} g, protein: {protein} g, "
        f"carbs: {carbs} g, fat: {fat} g, calories: {calories}"
    )


def render_upload():
    _enter_scan_page("upload")

    uploaded = st.file_uploader(
        "Upload a food photo", type=["jpg", "jpeg", "png", "webp"]
    )

    if uploaded:
        if st.session_state.get("upload_name") != uploaded.name:
            st.session_state.upload_name = uploaded.name
            _clear_scan()

        image = Image.open(uploaded)
        st.image(image, use_container_width=True)

        if st.button("Analyze photo", type="primary"):
            _analyze(image)
    else:
        st.session_state.upload_name = None
        _clear_scan()

    _render_results()


def render_camera():
    _enter_scan_page("camera")

    camera_on = st.toggle("Turn on camera", value=False)

    if not camera_on:
        _clear_scan()
        st.info("Switch the camera on to take a photo.")
        return

    shot = st.camera_input("Take a photo of your food")

    if shot:
        image = Image.open(shot)
        if st.button("Analyze photo", type="primary"):
            _analyze(image)
    else:
        _clear_scan()

    _render_results()