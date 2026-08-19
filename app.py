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

def vector_embedding(type_of_doc,uploaded_file,job_description):
    if st.button("submit"):
        if uploaded_file is not None:
            if job_description.strip():
                st.success("Job description received successfully!")
                file_name = uploaded_file.name
                save_to_local(uploaded_file,file_name)
                file = ingestion().run_pipeline(file_name,type_of_doc)
                docs = chunking().file_chunking(file)
                vector_db = ollama_embeding().vector_storage(docs)
                llm = Jd_match()
                llm.cal_match(vector_db,job_description)
                return vector_db
            else:
                st.error("Please provide a job description.")
                st.stop()

if __name__ == '__main__':
    st.header("Resume Screening and ATS Score Generation")
    doc_type = ['pdf','docx']
    type_of_doc = st.selectbox("please select the resume type",doc_type)
    job_description = st.text_area('Please provide the JD for the company')
    uploaded_file = ingestion().type_of_doc(type_of_doc)
    vector_db = vector_embedding(type_of_doc,uploaded_file,job_description)

    



