import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader  # ✅ updated
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings  # ✅ updated for OpenAI embeddings
from langchain_community.vectorstores import FAISS  # ✅ updated

# Load environment variables
load_dotenv()
openai_api_key = os.getenv("OPENAI_API_KEY")

# File path
pdf_path = os.path.join("data", "Elite Luxe Events.pdf")

# Load PDF
print("📄 Loading PDF...")
loader = PyPDFLoader(pdf_path)
docs = loader.load()

# Split text into chunks
print("✂️ Splitting text into chunks...")
splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
chunks = splitter.split_documents(docs)

# Create embeddings
print("🔍 Creating embeddings...")
embeddings = OpenAIEmbeddings(openai_api_key=openai_api_key)

# Store in FAISS vector DB
db = FAISS.from_documents(chunks, embeddings)
db.save_local("db/event_vector_db")

print("✅ Vector DB created successfully in db/event_vector_db/")
