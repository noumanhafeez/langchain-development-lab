from langchain_core.prompts import ChatPromptTemplate
from models.llm import llm


def rewrite_resume(state):

    prompt = ChatPromptTemplate.from_template(
"""
You are a resume editor.

CRITICAL RULES:
- Do NOT change resume format
- Do NOT modify sections except Skills and Projects
- Keep everything else EXACTLY same
- Do NOT invent new companies or experience
- Only optimize wording for ATS

JOB DESCRIPTION:
{skills}

ORIGINAL RESUME:
{resume}

TASK:
1. Extract Skills section and improve it
2. Extract Projects section and adapt them to job description
3. Keep everything else unchanged
4. Return FINAL resume in SAME FORMAT
"""
    )

    chain = prompt | llm

    result = chain.invoke({
        "resume": state["resume_text"],
        "skills": state["extracted_skills"]
    })

    return {
        "optimized_resume": result.content
    }