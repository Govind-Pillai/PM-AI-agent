import sys
import os

sys.path.append(os.path.join(os.path.dirname(__file__), "src"))

import streamlit as st
from orchestrator.orchestrator import run_orchestrator
from db.chat_db import save_message, load_messages, clear_messages

st.set_page_config(page_title="PM AI Agent", page_icon=":robot_face:", layout="wide")

st.title("PM AI Agent")
st.caption("CrewAI + LM Studio")

if "messages" not in st.session_state:
    st.session_state.messages = load_messages()

def clear_chat():
    clear_messages()
    st.session_state.messages = []

st.sidebar.button("Clear Chat", on_click=clear_chat)

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    save_message("user", prompt)

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = run_orchestrator(prompt)

            if hasattr(result, "raw"):
                response_text = result.raw
            elif hasattr(result, "string_output"):
                response_text = result.string_output
            elif hasattr(result, "__str__"):
                response_text = str(result)
            else:
                response_text = str(result)

            st.markdown(response_text)

    st.session_state.messages.append({"role": "assistant", "content": response_text})
    save_message("assistant", response_text)
