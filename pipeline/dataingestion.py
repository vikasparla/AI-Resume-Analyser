import streamlit as st
from langchain_community.document_loaders import PyPDFLoader,Docx2txtLoader,TextLoader

class ingestion:
    def __init__(self):
        return None

    def pdf_loader(self, file_path):
        pdf = PyPDFLoader(file_path)
        doc = pdf.load()
        return doc

    def doc_loader(self, file_path):
        print(file_path)
        docx = Docx2txtLoader(file_path=file_path)
        doc = docx.load()
        return doc

    def type_of_doc(self, type_of_doc):
        if type_of_doc == 'pdf':
            uploaded_file = st.file_uploader("upload_resume",type = ["pdf"])
            return uploaded_file
        elif type_of_doc == 'docx':
            uploaded_file = st.file_uploader("upload_resume",type = ["docx"])
            return uploaded_file
        else: 
            print("Please upload a valid file type (PDF or DOCX).")
            return None
        
    def run_pipeline(self, file_name, file_type):
        if file_type == 'pdf':
            file = self.pdf_loader(f'uploads/{file_name}')
        elif file_type == 'docx':
            file = self.doc_loader(f'uploads/{file_name}')
        else:
            print('Not supported file')
        return file

    