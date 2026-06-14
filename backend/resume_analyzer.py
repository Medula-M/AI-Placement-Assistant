def create_resume_prompt(resume_text):

    resume_text = resume_text[:3000]

    return f"""
You are an expert technical recruiter.

Analyze this resume and provide:

1. Resume Score (out of 100)
2. Top 5 Strengths
3. Top 5 Weaknesses
4. Missing Skills
5. ATS Suggestions
6. 10 Technical Interview Questions
7. 5 HR Questions

Resume:

{resume_text}
"""