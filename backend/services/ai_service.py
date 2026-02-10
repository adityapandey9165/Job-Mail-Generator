from langchain_groq import ChatGroq
from langchain.prompts import PromptTemplate
import os

class AIService:
    def __init__(self):
        self.llm = ChatGroq(model_name="llama-3.3-70b-versatile", groq_api_key=os.getenv("GROQ_API_KEY"))

    def generate_email(self, job_desc, user_skills):
        prompt = PromptTemplate.from_template(
            "Write a cold email for this job: {job_desc}. Use these skills from my resume: {skills}."
        )
        chain = prompt | self.llm
        return chain.invoke({"job_desc": job_desc, "skills": user_skills}).content