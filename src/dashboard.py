import streamlit as st
from src.report import create_report


def show_dashboard(data):

    score = int(data["score"])

    # ------------------ TOP CARDS ------------------ #

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric("📊 ATS Score", f"{score}%")

    with col2:
        st.metric("💪 Strengths", len(data["strengths"]))

    with col3:
        st.metric("❌ Missing", len(data["missing"]))

    with col4:
        st.metric("🎤 Questions", len(data["questions"]))

    st.divider()

    # ------------------ SCORE ------------------ #

    st.subheader("Overall Resume Match")

    st.progress(score / 100)

    if score >= 85:
        st.success("Excellent match for this Job Description.")
    elif score >= 70:
        st.warning("Good match. A few improvements can increase your ATS score.")
    else:
        st.error("Resume needs improvement to match the Job Description.")

    st.divider()

    # ------------------ STRENGTHS ------------------ #

    st.subheader("💪 Resume Strengths")

    if data["strengths"]:
        for item in data["strengths"]:
            st.success(item)

    st.divider()

    # ------------------ MISSING ------------------ #

    st.subheader("⚠ Missing Skills")

    if data["missing"]:
        for item in data["missing"]:
            st.error(item)

    st.divider()

    # ------------------ IMPROVEMENTS ------------------ #

    st.subheader("📝 Resume Improvements")

    if data["improvements"]:
        for item in data["improvements"]:
            st.info(item)

    st.divider()

    # ------------------ QUESTIONS ------------------ #

    st.subheader("🎤 Interview Questions")

    if data["questions"]:
        for i, q in enumerate(data["questions"], 1):
            st.write(f"**{i}. {q}**")

    st.divider()

    # ------------------ PDF ------------------ #

    pdf = create_report(data)

    with open(pdf, "rb") as f:

        st.download_button(
            "📥 Download ATS Report",
            data=f,
            file_name="ATS_Report.pdf",
            mime="application/pdf",
            use_container_width=True
        )