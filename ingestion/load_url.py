from langchain_community.document_loaders import WebBaseLoader

def load_url_data(url):
    loader = WebBaseLoader(url)
    documents = loader.load()
    return documents