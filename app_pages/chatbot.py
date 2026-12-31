import os

import streamlit as st
from google import genai
from google.genai import types

MODEL = "gemini-3.5-flash-lite" # replace with a model name shown in your AI Studio
SYSTEM = (
    "You are a friendly nutrition assistant inside Food Scanner AI. "
    "Give short, practical answers. Nutrition values are approximate, "
    "not medical advice."
)


@st.cache_resource
def get_client():
    key = st.secrets.get("GEMINI_API_KEY") or os.getenv("GEMINI_API_KEY")
    if not key:
        return None
    return genai.Client(api_key=key)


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

    contents = [
        types.Content(
            role="user" if m["role"] == "user" else "model",
            parts=[types.Part(text=m["text"])],
        )
        for m in st.session_state.chat_history
    ]

    with st.chat_message("assistant"):
        try:
            with st.spinner("Thinking..."):
                reply = client.models.generate_content(
                    model=MODEL,
                    contents=contents,
                    config=types.GenerateContentConfig(system_instruction=SYSTEM),
                ).text
        except Exception as exc:
            reply = f"Sorry, the chatbot failed: {exc}"
        st.markdown(reply)

    st.session_state.chat_history.append({"role": "assistant", "text": reply})