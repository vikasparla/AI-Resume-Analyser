from langchain_text_splitters import RecursiveCharacterTextSplitter

class chunking():
    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size = 700,
              chunk_overlap = 70
              )
        return None

    def file_chunking(self, file):
        docs = self.splitter.split_documents(file)
        return docs

    def text_chunking(self,doc):
        docs = self.splitter.split_text(doc)
        return docs
