import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, OpenAI  # ✅ updated imports
from langchain_community.vectorstores import FAISS  # ✅ updated

# Load environment variables
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

# Load FAISS DB
embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)
db = FAISS.load_local("db/event_vector_db", embeddings, allow_dangerous_deserialization=True)

def query_rag(question: str) -> str:
    # Retrieve top relevant chunks
    docs = db.similarity_search(question, k=3)
    context = "\n".join([d.page_content for d in docs])

    # Send to OpenAI LLM
    llm = OpenAI(temperature=0, openai_api_key=openai_api_key)
    prompt = f"Answer the question based on the context below:\n\n{context}\n\nQuestion: {question}\nAnswer:"
    answer = llm(prompt)

    return answer
