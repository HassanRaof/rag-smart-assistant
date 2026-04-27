from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from config import config

class VectorStoreManager:
    def __init__(self):
        # استخدام نموذج Embeddings مجاني ومحلي (بدون API)
        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )
        self.vector_store = None
    
    def create_index(self, chunks):
        self.vector_store = FAISS.from_documents(chunks, self.embeddings)
        return self.vector_store
    
    def search(self, query, k=3):
        if not self.vector_store:
            return None
        return self.vector_store.similarity_search(query, k=k)