from symtable import Class
from pydantic import BaseModel
from typing import List


class ATSResult(BaseModel):
    score_breakdown: dict

    matching_skills: List[str]

    missing_skills: List[str]

    additional_skills: List[str]

    strengths: List[str]

    weaknesses: List[str]

    resume_improvement_suggestions: List[str]

    interview_questions: List[str]

class JDSkills(BaseModel):
    skills: List[str]

class Skill_analysis(BaseModel):
    matching_skills: List[str]
    missing_skills: List[str]