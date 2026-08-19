import os
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
from langchain_core.prompts import PromptTemplate
# from langchain_community.chat_models import ChatOllama
from langchain_ollama import ChatOllama
import streamlit as st
from pipeline.output_schema import ATSResult

class Model_building:
    def __init__(self):
        pass

    def get_retriever(self,vector_db):
        self.retriever = vector_db.as_retriever(search_kwargs = {'k':5})
        return None

    def ats_score_generation(self, response):
        matching = len(response.matching_skills)
        missing = len(response.missing_skills)

        total_skills = matching + missing

        technical_score = (
            matching / total_skills * 40
            if total_skills > 0
            else 0
        )
        return round(technical_score, 2)
################### old ##################                                                
    # def relavent_chunk(self, job_description,vector_db):
    #     # print(len(job_description))
    #     retriever = self.get_retriever(vector_db)
    #     docs = retriever.invoke(job_description)
    #     resume = '\n\n'.join(doc.page_content for doc in docs)
    #     # print(len(resume),resume[0:10])
    #     return resume
#######################################

    def relavent_chunk(self, jd_chunks):
        all_docs = []
        for jd_chunk in jd_chunks:
            docs = self.retriever.invoke(jd_chunk)
            # resume = '\n\n'.join(doc.page_content for doc in docs)

            all_docs.extend(docs)
        unique_docs = {}

        for doc in all_docs:
            unique_docs[doc.page_content] = doc

        unique_docs = list(unique_docs.values())

        resume = "\n\n".join(
            doc.page_content for doc in unique_docs
        )
        print('#############################test start####################')
        print(resume)
        print('#############################test end####################')
        return resume

        # print(len(job_description))        return resume


    def prompt(self, job_description, chunked_jd, jd_skills):
        resume = self.relavent_chunk(chunked_jd)
        ats_prompt = PromptTemplate(
        input_variables=["resume", "job_description","jd_skills"],
        template='''
        You are an ATS resume analyzer.

Compare the Job Description skills against the candidate's resume.

================ RESUME ================

{resume}

================ JOB DESCRIPTION SKILLS ================

{jd_skills}

================ RULE ================

For EVERY skill in the Job Description Skills list:

- If the skill is explicitly present in the resume, classify it as MATCHING.
- If the skill is not explicitly present in the resume, classify it as MISSING.

Rules:

1. Evaluate every skill in the list.
2. Do not create new skills.
3. Do not remove skills.
4. Do not rename skills.
5. Do not infer one technology from another.
6. A skill must appear in exactly one category.
7. Use only information explicitly present in the resume.

Examples:

Python → present in resume → MATCHING

Azure DevOps → present in resume → MATCHING

Azure ML → Azure Machine Learning is present in resume → MATCHING

RAG → not present in resume → MISSING

Azure AI Foundry → not present in resume → MISSING

Return ONLY JSON:

{{
    "matching_skills": [],
    "missing_skills": []
}}
'''
)
        final_prompt = ats_prompt.format(resume = resume,job_description = job_description,jd_skills = jd_skills)
        # print('#############################prompt start####################')
        # print(final_prompt)
        # print('#############################prompt end####################')
        return final_prompt

    def chat (self,job_description, chunked_jd, jd_skills):
        llm = ChatOllama(
            model="gemma:2b",
            temperature=0
            )
        jd_skills="\n".join(f"- {skill}" for skill in jd_skills)
        final_prompt = self.prompt(job_description,chunked_jd, jd_skills)
        structured_llm = llm.with_structured_output(ATSResult)
        response = structured_llm.invoke(final_prompt)
        # response = llm.invoke(final_prompt)
        print('content response',response)
        print(type(response))
        return response

    def strem_output(self,result):
        ats_score = self.ats_score_generation(result)
        print(type(result),result)
        st.metric("ATS Score",ats_score)
        st.write("matching_skills",result.matching_skills)
        st.write("missing_skills",result.missing_skills)
        st.write("additional_skills", result.additional_skills)
        st.write("strengths",result.strengths)


    

