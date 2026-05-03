def optimize_resume(resume, job):
    resume_skills = resume.get("skills", [])
    job_description_words = job["job_description"].split()
    optimized_skills = list(set(resume_skills + job_description_words))
    resume["skills"] = optimized_skills
    return resume