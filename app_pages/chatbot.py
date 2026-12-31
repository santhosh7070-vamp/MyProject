import os

import streamlit as st
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite"
SYSTEM = (
    "You are a friendly nutrition assistant inside Food Scanner AI. "
    "Give short, practical answers. Nutrition values are approximate, "
    "not medical advice."
)


@st.cache_resource
def get_client():
    key = None
    try:
        key = st.secrets.get("GEMINI_API_KEY")
    except Exception:
        pass
    key = key or os.getenv("GEMINI_API_KEY")
    if not key:
        return None
    return genai.Client(api_key=key)


def ask_gemini(client, history: list) -> str:
    contents = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part(text=m["text"])],
        )
        for m in history
    ]
    response = client.models.generate_content(
        model=MODEL,
        contents=contents,
        config=types.GenerateContentConfig(system_instruction=SYSTEM),
    )
    return response.text or "I could not generate a reply. Please try again."


st.title("💬 Nutrition Chatbot")

client = get_client()
if client is None:
    st.error("GEMINI_API_KEY is missing. Add it under Settings → Secrets.")
    st.stop()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

for msg in st.session_state.chat_history:
    with st.chat_message(msg["role"]):
        st.markdown(msg["text"])

prompt = st.chat_input("Ask about food or nutrition")
if prompt:
    st.session_state.chat_history.append({"role": "user", "text": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                reply = ask_gemini(client, st.session_state.chat_history)
        except Exception as exc:
            reply = f"Sorry, the chatbot failed: {exc}"
        st.markdown(reply)

    st.session_state.chat_history.append({"role": "assistant", "text": reply})