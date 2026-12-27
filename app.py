import streamlit as st
from agent import get_response

st.set_page_config(
    page_title="AI Customer Support Agent",
    page_icon="🤖"
)

st.title("🤖 AI Customer Support Agent")
st.write("Welcome! How can I help you today?")

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

question = st.chat_input("Ask your question here...")

if question:
    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    with st.chat_message("user"):
        st.write(question)

    response = get_response(question)

    st.session_state.messages.append({
        "role": "assistant",
        "content": response
    })

    with st.chat_message("assistant"):
        st.write(response)