from src.prompts import ATS_PROMPT
from src.llm import ask_llm


def analyze_resume(resume, job_description):

    prompt = ATS_PROMPT.format(
        resume=resume,
        job_description=job_description
    )

    return ask_llm(prompt)