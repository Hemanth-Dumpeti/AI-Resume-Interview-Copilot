import streamlit as st
from src.llm import ask_llm


def generate_interview_questions(job_description, resume_text):

    prompt = f"""
You are an expert Technical Interviewer.

Based on the following Resume and Job Description,
generate:

1. 5 HR Questions
2. 5 Technical Questions
3. 5 Project-Based Questions

Return ONLY in this format.

HR:
- Question
- Question

Technical:
- Question
- Question

Projects:
- Question
- Question

Resume:
{resume_text}

Job Description:
{job_description}
"""

    return ask_llm(prompt)


def interview_page():

    st.header("🎤 AI Mock Interview")

    if "resume_text" not in st.session_state:
        st.warning("Please upload your resume first.")
        return

    job_description = st.session_state.get("job_description", "")

    if job_description == "":
        st.warning("Please paste a Job Description first.")
        return

    if st.button("🚀 Generate Interview Questions"):

        with st.spinner("Preparing Interview..."):

            questions = generate_interview_questions(
                job_description,
                st.session_state.resume_text
            )

        st.success("Interview Questions Generated!")

        st.markdown(questions)

    st.divider()

    st.subheader("💡 Interview Tips")

    st.info("""
✔ Keep answers under 2 minutes.

✔ Use the STAR Method.

✔ Mention measurable achievements.

✔ Explain your projects confidently.

✔ End answers with business impact.
""")