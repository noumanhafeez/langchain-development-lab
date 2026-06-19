from langchain_core.prompts import ChatPromptTemplate

from models.llm import llm


def extract_skills(state):

    prompt = ChatPromptTemplate.from_template(
"""
Extract from job description:

Return STRICT JSON format:

{{
  "skills": [],
  "projects_needed": []
}}

Job Description:
{job}
"""
    )

    chain = prompt | llm

    result = chain.invoke({
        "job": state["job_description"]
    })

    return {
        "extracted_skills": result.content
    }