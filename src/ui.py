import streamlit as st


def load_css():
    st.markdown("""
    <style>

    /* ---------- APP ---------- */

    .stApp{
        background:#f5f7fb;
    }

    .main{
        padding-top:10px;
    }

    /* ---------- HEADER ---------- */

    .title{
        font-size:42px;
        font-weight:800;
        color:#2563eb;
        margin-bottom:0;
    }

    .subtitle{
        color:#64748b;
        font-size:18px;
        margin-top:-10px;
        margin-bottom:25px;
    }

    /* ---------- BUTTON ---------- */

    .stButton>button{

        width:100%;

        height:50px;

        border-radius:12px;

        border:none;

        background:#2563eb;

        color:white;

        font-weight:bold;

        transition:0.3s;
    }

    .stButton>button:hover{

        background:#1d4ed8;

    }

    /* ---------- METRIC ---------- */

    div[data-testid="stMetric"]{

        background:white;

        border-radius:15px;

        padding:20px;

        box-shadow:0 2px 12px rgba(0,0,0,.08);

        border:1px solid #e5e7eb;

    }

    /* ---------- SIDEBAR ---------- */

    section[data-testid="stSidebar"]{

        background:#0f172a;

    }

    section[data-testid="stSidebar"] *{

        color:white;

    }

    /* ---------- CHAT ---------- */

    div[data-testid="stChatMessage"]{

        border-radius:12px;

        padding:10px;

    }

    /* ---------- EXPANDER ---------- */

    .streamlit-expanderHeader{

        font-weight:bold;

        color:#2563eb;

    }

    </style>
    """, unsafe_allow_html=True)


def page_header():

    st.markdown("""
    <div class="title">

    🤖 AI Resume & Interview Copilot

    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div class="subtitle">

    Analyze Resume • ATS Score • Resume Chat • Interview Preparation

    </div>
    """, unsafe_allow_html=True)

    st.divider()


def sidebar():

    with st.sidebar:

        st.title("🚀 Dashboard")

        st.divider()

        st.success("AI Ready")

        st.write("📄 Resume Upload")

        st.write("📊 ATS Analysis")

        st.write("💬 Resume Chat")

        st.write("🎤 Interview Prep")

        st.write("📥 PDF Report")

        st.divider()

        st.info("Version 2.0")