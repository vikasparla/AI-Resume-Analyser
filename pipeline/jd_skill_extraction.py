from langchain_ollama import ChatOllama
from pipeline.output_schema import JDSkills
class Skill_extraction:
    def __init__(self):
        pass

    def extract_Jd_skills(self, job_description):
        llm = ChatOllama(
        model="gemma:2b",
        temperature=0
    )
        prompt = f"""
        You are an expert technical recruiter.

        Extract the important technical skills, technologies, tools,
        frameworks, platforms, and technical competencies explicitly
        mentioned in the following Job Description.

        JOB DESCRIPTION:

        {job_description}

        Rules:

        1. Extract only skills explicitly mentioned in the JD.
        2. Do not invent skills.
        3. Do not infer related technologies.
        4. Do not extract generic words such as "communication",
        "teamwork", or "leadership" unless they are specifically
        technical requirements.
        5. Keep each skill as a separate item.
        6. Remove duplicate skills.
        7. Return only the skills required for evaluating technical
        resume-to-JD matching.
        """

        structured_llm = llm.with_structured_output(JDSkills)

        response = structured_llm.invoke(prompt)
        jd_skills = list(dict.fromkeys(response.skills))
        print("Skill response start")
        print(jd_skills)
        print("Skill response end")
        return jd_skills
            