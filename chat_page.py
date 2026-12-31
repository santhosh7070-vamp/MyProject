import requests
import streamlit as st

from config import OLLAMA_URL, CHAT_MODEL


def render_chat():
    st.markdown("## 💬 Ask about your food")

    if "messages" not in st.session_state:
        st.session_state["messages"] = []

    detected = st.session_state.get("detected", [])
    context = ""
    if detected:
        context = " The user recently scanned: " + ", ".join(
            f"{d.get('food', 'food')} ({d.get('grams', 0):.0f}g)" for d in detected
        )
        st.caption("Context: " + ", ".join(d.get("food", "food") for d in detected))

    system_prompt = (
        "You are a helpful nutrition assistant. Answer questions about food, "
        "calories, protein, carbs, and healthy eating clearly and briefly. "
        "For medical questions, add that you are not a doctor." + context
    )

    suggestions = [
        "Is this meal healthy?",
        "How can I add more protein?",
        "Suggest a lighter swap",
    ]
    chip_cols = st.columns(len(suggestions))
    clicked = None
    for col, text in zip(chip_cols, suggestions):
        if col.button(text, use_container_width=True):
            clicked = text

    for msg in st.session_state["messages"]:
        with st.chat_message(msg["role"]):
            st.write(msg["content"])

    user_input = st.chat_input("Ask something like: Is this meal healthy?") or clicked

    if user_input:
        st.session_state["messages"].append({"role": "user", "content": user_input})

        with st.chat_message("user"):
            st.write(user_input)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                convo = system_prompt + "\n\n"
                for msg in st.session_state["messages"]:
                    convo += f"{msg['role']}: {msg['content']}\n"
                convo += "assistant:"

                try:
                    response = requests.post(
                        OLLAMA_URL,
                        json={"model": CHAT_MODEL, "prompt": convo, "stream": False},
                        timeout=180,
                    )
                    response.raise_for_status()
                    reply = response.json()["response"].strip()
                    if not reply:
                        reply = "The model returned an empty response."
                except Exception as e:
                    reply = f"Ollama error: {e}"

            st.write(reply)
            st.session_state["messages"].append({"role": "assistant", "content": reply})

    if st.session_state["messages"]:
        if st.button("🗑️ Clear chat"):
            st.session_state["messages"] = []
            st.rerun()