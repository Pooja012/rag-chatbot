import streamlit as st
from rag import answer

st.set_page_config(page_title="RAG Chatbot", page_icon= "🤖")
st.title("🤖 Document Chatbot")

if "messages" not in st.session_state:
    st.session_state.messages = []

for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

if question := st.chat_input("Ask a question about the documents..."):
    st.session_state.messages.append({"role": "user", "content": question})
    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                reply, sources = answer(question)
                text = reply + (f"\n\n**Sources:** {', '.join(sources)}" if sources else "")
            except Exception as e:
                text = f"Error: {e}"
        st.markdown(text)
    st.session_state.messages.append({"role": "assistant", "content": text})
        