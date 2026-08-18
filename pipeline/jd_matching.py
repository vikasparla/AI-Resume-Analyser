from pipeline.doc_split import chunking
from pipeline.llm import Model_building
import streamlit as st
from pipeline.jd_skill_extraction import Skill_extraction
class Jd_match:
    def __init__(self):
        pass

    def jd_chunking(self, job_description):
        chunked_jd = chunking().text_chunking(job_description)
        print(len(chunked_jd))
        return chunked_jd

    def cal_match(self, vector_db,job_description):
        ai = Model_building()
        chunked_jd = self.jd_chunking(job_description)
        ai.get_retriever(vector_db)
        jd_skills = Skill_extraction().extract_Jd_skills(job_description)
        response = ai.chat(job_description,chunked_jd,jd_skills)
        st.write("matching_skills",response.required_skills)
        # ai.strem_output(response)
        return None
        