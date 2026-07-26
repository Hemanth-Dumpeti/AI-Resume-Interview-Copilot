from src.rag import create_vectorstore, retrieve_context
from src.llm import answer_resume_question

resume = """
Hemanth knows Python, SQL, Machine Learning and Streamlit.

He built an AI Resume Copilot using LangChain, FAISS and Groq.

He enjoys solving LeetCode problems.
"""

db = create_vectorstore(resume)

question = "What technologies did Hemanth use?"

context = retrieve_context(db, question)

answer = answer_resume_question(context, question)

print("\nContext:\n")
print(context)

print("\nAnswer:\n")
print(answer)