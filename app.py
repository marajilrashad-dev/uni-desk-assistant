import streamlit as st
import config
from llm import ask_llm
from rag import load_store, search

st.set_page_config(page_title="Uni Help Desk", page_icon="🎓")
st.title("Uni Help Desk")
st.caption("Ask about attendance, fees, exams, the library or the hostel.")

store = st.cache_resource(load_store)()


def show(message):
    with st.chat_message(message["role"]):
        st.write(message["content"])
        if message.get("sources"):
            st.caption("Source: " + ", ".join(message["sources"]))


if "messages" not in st.session_state:
    st.session_state.messages = []
for m in st.session_state.messages:
    show(m)

if question := st.chat_input("Type your question"):
    user = {"role": "user", "content": question}
    show(user)
    try:
        found = search(question, *store)
        text, sources = config.NOT_FOUND, []
        if found:
            with st.spinner("Checking the documents..."):
                text = ask_llm(question, found, st.secrets["GROQ_API_KEY"])
            if config.NOT_FOUND not in text:
                sources = sorted({c["source"] for c in found})
    except Exception:
        st.error("Couldn't get an answer. Please try again in a minute.")
    else:
        reply = {"role": "assistant", "content": text, "sources": sources}
        show(reply)
        st.session_state.messages += [user, reply]
