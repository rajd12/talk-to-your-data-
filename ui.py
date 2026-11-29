import requests
import streamlit as st

st.title("UrbanNest AI Analyst")
question = st.chat_input("Ask a question about the data...")

if question:
    st.chat_message("user").write(question)
    with st.spinner("Thinking..."):
        r = requests.post(
            "http://127.0.0.1:8000/ask",
            json={"question": question},
            timeout=180,
        )
        data = r.json()
    st.chat_message("assistant").write(data["answer"])
    if data["sql"]:
        with st.expander("SQL used"):
            st.code(data["sql"], language="sql")