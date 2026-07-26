import streamlit as st
from src.rag import retrieve_context
from src.llm import answer_resume_question


def show_chat():

    st.subheader("💬 Chat with Your Resume")

    # Initialize chat history
    if "chat_history" not in st.session_state:
        st.session_state.chat_history = []

    if "vectorstore" not in st.session_state or st.session_state.vectorstore is None:
        st.info("📄 Upload a resume first to start chatting.")
        return

    # ---------------- Suggested Questions ---------------- #

    st.markdown("### 💡 Suggested Questions")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("📌 Summarize my resume"):
            st.session_state.suggested_question = "Summarize my resume"

        if st.button("💻 What are my technical skills?"):
            st.session_state.suggested_question = "What are my technical skills?"

    with col2:
        if st.button("🚀 Explain my projects"):
            st.session_state.suggested_question = "Explain my projects"

        if st.button("🎯 What are my strengths?"):
            st.session_state.suggested_question = "What are my strengths?"

    # ---------------- Show Chat History ---------------- #

    st.divider()

    for chat in st.session_state.chat_history:

        with st.chat_message("user"):
            st.write(chat["question"])

        with st.chat_message("assistant"):
            st.write(chat["answer"])

    # ---------------- Chat Input ---------------- #

    question = st.chat_input("Ask anything about your resume...")

    # Suggested question support
    if "suggested_question" in st.session_state:
        question = st.session_state.suggested_question
        del st.session_state["suggested_question"]

    if question:

        with st.chat_message("user"):
            st.write(question)

        with st.spinner("🔍 Searching your resume..."):
            context = retrieve_context(
                st.session_state.vectorstore,
                question
            )

        with st.spinner("🤖 Thinking..."):
            answer = answer_resume_question(
                context,
                question
            )

        with st.chat_message("assistant"):
            st.write(answer)

        st.session_state.chat_history.append({
            "question": question,
            "answer": answer
        })

    st.divider()

    col1, col2 = st.columns(2)

    with col1:

        if st.button("🗑 Clear Chat", use_container_width=True):
            st.session_state.chat_history = []
            st.rerun()

    with col2:

        st.info(f"💬 Messages: {len(st.session_state.chat_history)}")