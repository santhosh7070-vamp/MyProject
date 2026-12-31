import streamlit as st

from layout import narrow_page
from vision import chat_reply

narrow_page(860)

st.markdown("## 💬 Ask about your food")

if "messages" not in st.session_state:
    st.session_state.messages = []

if st.button("Clear chat"):
    st.session_state.messages = []
    st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

suggestions = ["Is this a balanced meal?", "How can I add more protein?", "Is this healthy?"]
picked = None
cols = st.columns(len(suggestions))
for col, text in zip(cols, suggestions):
    if col.button(text):
        picked = text

prompt = st.chat_input("Ask something about your meal...") or picked

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    context = st.session_state.get("scan_context", "No scan yet.")
    try:
        reply = chat_reply(prompt, context)
    except Exception:
        reply = "I could not reach the chat model. Is Ollama running?"

    st.session_state.messages.append({"role": "assistant", "content": reply})
    with st.chat_message("assistant"):
        st.markdown(reply)