def get_retriever(vector_store):
    return vector_store.as_retriever()

def retrieve_documents(retriever, query):
    return retriever.invoke(query)