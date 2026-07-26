import os
import streamlit as st

from src.pdf_reader import extract_text_from_pdf
from src.rag import create_vectorstore,retrieve_context
from src.ats_engine import analyze_resume
from src.parser import parse_ai_response
from src.report import create_report
from src.llm import ask_llm, answer_resume_question
from src.dashboard import show_dashboard
from src.chat import show_chat
from src.interview import interview_page
# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="AI Resume & Interview Copilot",
    page_icon="🤖",
    layout="wide"
)

# =====================================================
# SESSION STATE
# =====================================================

defaults = {
    "resume_text": "",
    "vectorstore": None,
    "analysis": None,
    "chat_history": [],
    "resume_uploaded": False,
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value

# =====================================================
# CSS
# =====================================================

st.markdown("""
<style>

/* Background */
.stApp{
    background-color:#f8fafc;
}

/* Main container */
.main{
    padding-top:20px;
}

/* Header */
.big-title{
    font-size:42px;
    font-weight:800;
    color:#2563eb;
}

.subtitle{
    font-size:18px;
    color:#64748b;
    margin-bottom:10px;
}

/* Buttons */
.stButton>button{
    width:100%;
    height:52px;
    border-radius:12px;
    border:none;
    background:#2563eb;
    color:white;
    font-weight:bold;
    transition:.3s;
}

.stButton>button:hover{
    background:#1d4ed8;
}

/* Metric cards */
[data-testid="stMetric"]{
    background:white;
    border-radius:15px;
    padding:20px;
    box-shadow:0 4px 20px rgba(0,0,0,.08);
}

/* Expander */
.streamlit-expanderHeader{
    font-weight:bold;
    color:#2563eb;
}

/* Sidebar */
section[data-testid="stSidebar"]{
    background:#0f172a;
}

section[data-testid="stSidebar"] *{
    color:white;
}

</style>
""", unsafe_allow_html=True)
# =====================================================
# HEADER
# =====================================================
st.markdown("""
<div class='big-title'>
🤖 AI Resume & Interview Copilot
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class='subtitle'>
Analyze your resume, improve ATS score, chat with your resume using AI, and prepare for interviews.
</div>
""", unsafe_allow_html=True)

st.divider()


# =====================================================
# SIDEBAR
# =====================================================
with st.sidebar:

    st.image(
        "https://raw.githubusercontent.com/streamlit/streamlit/develop/examples/data/logo.png",
        width=120
    )

    st.title("AI Resume Copilot")

    st.divider()

    if st.session_state.resume_uploaded:
        st.success("✅ Resume Uploaded")
    else:
        st.warning("📄 Upload Resume")

    st.divider()

    st.write("### Features")

    st.write("📊 ATS Analysis")
    st.write("💬 Resume Chat")
    st.write("🎤 Interview Prep")
    st.write("📄 PDF Report")

    st.divider()

    st.info("Version 2.0")


# =====================================================
# UPLOAD AREA
# =====================================================

left, right = st.columns(2)

with left:

    uploaded_resume = st.file_uploader(
        "📄 Upload Resume",
        type=["pdf"]
    )

with right:


    st.subheader("💼 Job Description")

    job_description = st.text_area(
        "Paste Job Description",
        height=250,
        key="job_description_input"
    )

    # Save Job Description for all tabs
    st.session_state.job_description = job_description

st.divider()

# =====================================================
# PROCESS RESUME
# =====================================================

if uploaded_resume is not None:

    os.makedirs("uploads", exist_ok=True)

    resume_path = os.path.join(
        "uploads",
        uploaded_resume.name
    )

    with open(resume_path, "wb") as f:
        f.write(uploaded_resume.getbuffer())

    # Only create vectorstore once
    if not st.session_state.resume_uploaded:

        with st.spinner("Reading Resume..."):

            resume_text = extract_text_from_pdf(resume_path)

            vectorstore = create_vectorstore(resume_text)

            st.session_state.resume_text = resume_text
            st.session_state.vectorstore = vectorstore
            st.session_state.resume_uploaded = True

        st.success("✅ Resume Uploaded Successfully")

    with st.expander("📄 Resume Preview"):

        st.write(st.session_state.resume_text[:3000])

# =====================================================
# TABS
# =====================================================

tab1, tab2, tab3 = st.tabs(
    [
        "📊 ATS Analysis",
        "💬 Chat with Resume",
        "🎤 Interview Prep"
    ]
)
# =====================================================
# TAB 1 : ATS ANALYSIS
# =====================================================

with tab1:

    st.subheader("📊 ATS Resume Analysis")

    analyze = st.button(
        "🚀 Analyze Resume",
        use_container_width=True,
        type="primary"
    )

    if analyze:

        if st.session_state.resume_text == "":
            st.warning("Please upload your resume.")

        elif job_description.strip() == "":
            st.warning("Please paste a Job Description.")

        else:

            with st.spinner("🤖 AI is analyzing your resume..."):

                result = analyze_resume(
                    st.session_state.resume_text,
                    job_description
                )

                data = parse_ai_response(result)

                # Save analysis permanently
                st.session_state.analysis = data

            st.success("✅ Analysis Completed!")

    # -------------------------------------------------
    # SHOW ANALYSIS
    # -------------------------------------------------

    if st.session_state.analysis is not None:

        show_dashboard(
            st.session_state.analysis
        )

        # ---------------- Strengths ---------------- #

        

        # ---------------- Missing ---------------- #


        # ---------------- Download PDF ---------------- #

        
            # =====================================================
# TAB 2 : CHAT WITH RESUME
# =====================================================

with tab2:

    st.subheader("💬 Chat with Your Resume")

    if st.session_state.vectorstore is None:

        st.info("📄 Please upload your resume first.")

    else:

        st.write("Ask anything about your resume.")

        # ---------------- SHOW OLD CHAT ---------------- #

        for chat in st.session_state.chat_history:

            with st.chat_message("user"):
                st.write(chat["question"])

            with st.chat_message("assistant"):
                st.write(chat["answer"])

        # ---------------- CHAT INPUT ---------------- #

        question = st.chat_input(
            "Ask a question about your resume..."
        )

        if question:

            # Show user message
            with st.chat_message("user"):
                st.write(question)

            # Retrieve context
            with st.spinner("Searching Resume..."):

                context = retrieve_context(
                    st.session_state.vectorstore,
                    question
                )

            # Generate answer
            with st.spinner("Generating Answer..."):

                answer = answer_resume_question(
                    context,
                    question
                )

            # Show AI message
            with st.chat_message("assistant"):
                st.write(answer)

            # Save history
            st.session_state.chat_history.append(
                {
                    "question": question,
                    "answer": answer
                }
            )

        st.divider()

        col1, col2 = st.columns(2)

        with col1:

            if st.button("🗑 Clear Chat"):

                st.session_state.chat_history = []

                st.rerun()

        with col2:

            st.caption(
                f"Messages : {len(st.session_state.chat_history)}"
            )
with tab3:
    interview_page()