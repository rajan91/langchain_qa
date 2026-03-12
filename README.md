# langchain_qa
Use LangChain to read content from a URL
1️⃣ Architecture Overview
User Query
    │
    ▼
Frontend (CLI / Streamlit)
    │
    ▼
Retriever Layer
    │
    ▼
Vector Store (FAISS)
    │
    ▼
Embedding Model
    │
    ▼
Text Splitter
    │
    ▼
URL Loader (WebBaseLoader)
    │
    ▼
Website Content
2️⃣ Project Folder Structure
url_qa_langchain/
│
├── main.py
├── config.py
│
├── ingestion/
│     └── load_url.py
│
├── processing/
│     └── text_splitter.py
│
├── embeddings/
│     └── embedding_model.py
│
├── vectorstore/
│     └── vector_store.py
│
├── retriever/
│     └── retriever.py
3️⃣ Install Dependencies
pip install langchain langchain-community langchain-openai faiss-cpu beautifulsoup4
4️⃣ config.py
import os

OPENAI_API_KEY = "your_openai_api_key"
URL = "https://en.wikipedia.org/wiki/Large_language_model"

os.environ["OPENAI_API_KEY"] = OPENAI_API_KEY
5️⃣ ingestion/load_url.py
from langchain_community.document_loaders import WebBaseLoader

def load_url_data(url):
    loader = WebBaseLoader(url)
    documents = loader.load()
    return documents
6️⃣ processing/text_splitter.py
from langchain.text_splitter import RecursiveCharacterTextSplitter

def split_documents(documents):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    return splitter.split_documents(documents)
7️⃣ embeddings/embedding_model.py
from langchain_openai import OpenAIEmbeddings

def get_embedding_model():
    return OpenAIEmbeddings()
8️⃣ vectorstore/vector_store.py
from langchain_community.vectorstores import FAISS

def create_vector_store(docs, embeddings):
    vector_store = FAISS.from_documents(docs, embeddings)
    return vector_store
9️⃣ retriever/retriever.py
def get_retriever(vector_store):
    return vector_store.as_retriever()

def retrieve_documents(retriever, query):
    return retriever.get_relevant_documents(query)
🔟 main.py
from config import URL
from ingestion.load_url import load_url_data
from processing.text_splitter import split_documents
from embeddings.embedding_model import get_embedding_model
from vectorstore.vector_store import create_vector_store
from retriever.retriever import get_retriever, retrieve_documents

# Step 1 Load URL
documents = load_url_data(URL)

# Step 2 Split text
docs = split_documents(documents)

# Step 3 Embeddings
embeddings = get_embedding_model()

# Step 4 Vector Store
vector_store = create_vector_store(docs, embeddings)

# Step 5 Retriever
retriever = get_retriever(vector_store)

# Step 6 Query
query = input("Ask question from URL: ")

results = retrieve_documents(retriever, query)

# Step 7 Output
for doc in results:
    print("\n--- Relevant Content ---\n")
    print(doc.page_content)
6️⃣ Example Run
Ask question from URL: What is Large Language Model?

Output:

Large language models (LLMs) are deep learning models trained on large amounts of text...
7️⃣ Why This Architecture Is Good (Important for Interviews)

✔ Modular design
✔ Separation of concerns
✔ Easy to scale
✔ Easy to replace embeddings or vector DB
✔ Production ready

8️⃣ How This Looks in Real AI Systems
Data Source
    ↓
Data Ingestion
    ↓
Chunking
    ↓
Embedding Model
    ↓
Vector Database
    ↓
Retriever
    ↓
LLM
    ↓
Answer
