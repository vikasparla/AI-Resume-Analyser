from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import FAISS

class ollama_embeding():
    def __init__(self):
        self.embedding =(
            OllamaEmbeddings(model= 'mxbai-embed-large')
            )
        return None

    def vector_storage(self, docs):       
        print(type(docs))
        vectordb = FAISS.from_documents(docs,self.embedding)
        print(vectordb.index.ntotal)
        return vectordb
