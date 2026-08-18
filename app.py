import streamlit as st
from pipeline.dataingestion import ingestion
from pipeline.doc_split import chunking
from pipeline.embedding import ollama_embeding
from pipeline.llm import Model_building
from pipeline.jd_matching import Jd_match


def save_to_local(uploaded_file,file_name):
    with open(f'uploads/{file_name}',mode = 'wb') as f:
                f.write(uploaded_file.getbuffer())
                f.close()

def vector_embedding(type_of_doc):
    if type_of_doc == 'pdf':
        uploaded_file = st.file_uploader("upload_resume",type = ["pdf"])
        if st.button("submit"):
            if uploaded_file is not None:  
                file_name = uploaded_file.name
                save_to_local(uploaded_file,file_name)
                file = ingestion().run_pipeline(file_name,type_of_doc)
                docs = chunking().file_chunking(file)
                vector_db = ollama_embeding().vector_storage(docs)
                return vector_db
        
    elif type_of_doc == 'docx':
        uploaded_file = st.file_uploader("upload_resume",type = ["docx"])
        if st.button("submit"):
            if uploaded_file is not None:  
                file_name = uploaded_file.name
                save_to_local(uploaded_file, file_name)
                file = ingestion().run_pipeline(file_name,type_of_doc)
                docs = chunking().file_chunking(file)
                vector_db = ollama_embeding().vector_storage(docs)
                return vector_db
    else: 
        print("Please upload a valid file type (PDF or DOCX).")

if __name__ == '__main__':
    st.header("Resume Screening and ATS Score Generation")
    doc_type = ['pdf','docx']
    type_of_doc = st.selectbox("please select the resume type",doc_type)
    job_description = st.text_input('Please provide the JD for the company')
    if job_description:
        st.success("Job description received successfully!")
        vector_db = vector_embedding(type_of_doc)
        llm = Jd_match()
        llm.cal_match(vector_db,job_description)
    else:
        st.error("Please provide a job description.")
    



