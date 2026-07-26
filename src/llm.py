import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY"),
    temperature=0.3,
)


def ask_llm(prompt: str):
    response = llm.invoke(prompt)
    return response.content


def answer_resume_question(context, question):

    prompt = f"""
You are an AI Resume Assistant.

Answer ONLY using the resume information provided.

If the answer cannot be found in the resume, reply exactly:

"I couldn't find that information in the resume."

Resume:
------------------------
{context}
------------------------

Question:
{question}

Answer:
"""

    return ask_llm(prompt)