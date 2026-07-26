from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

def create_vectorstore(resume_text: str):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=100
    )

    docs = splitter.create_documents([resume_text])

    vectorstore = FAISS.from_documents(
        docs,
        embeddings
    )

    return vectorstore


def retrieve_context(vectorstore, question):
    docs = vectorstore.similarity_search(question, k=3)

    context = ""

    for doc in docs:
        context += doc.page_content + "\n\n"

    return context