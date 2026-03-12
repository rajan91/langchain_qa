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