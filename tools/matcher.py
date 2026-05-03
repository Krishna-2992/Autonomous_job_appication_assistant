import re


def match_resume(resume, job):
    """
    resume = {
        "skills": [...],
        "experience": "2 years experience in backend..."
    }

    job = {
        "skills": [...],
        "description": "...job text..."
    }
    """

    resume_skills = set(normalize(resume.get("skills", [])))
    job_skills = set(normalize(job.get("skills", [])))

    if not job_skills:
        return empty_result()

    # -------------------------
    # 1. Skill Matching
    # -------------------------
    matched = resume_skills & job_skills
    missing = job_skills - resume_skills

    skill_score = len(matched) / len(job_skills)

    # -------------------------
    # 2. Experience Matching
    # -------------------------
    job_exp = extract_experience(job.get("description", ""))
    resume_exp = extract_experience(resume.get("experience", ""))

    experience_score = compute_experience_score(resume_exp, job_exp)

    # -------------------------
    # 3. Final Weighted Score
    # -------------------------
    final_score = (
        0.7 * skill_score +
        0.3 * experience_score
    )

    return {
        "final_score": round(final_score, 3),
        "skill_score": round(skill_score, 3),
        "experience_score": round(experience_score, 3),
        "matched_skills": list(matched),
        "missing_skills": list(missing)
    }


# -------------------------
# Normalize skills
# -------------------------
def normalize(skills):
    normalized = []
    for s in skills:
        if not isinstance(s, str):
            continue
        s = s.lower().strip()
        normalized.append(s)
    return normalized


# -------------------------
# Extract experience (years)
# -------------------------
def extract_experience(text):
    """
    Extract numbers like:
    - "3+ years"
    - "5 years experience"
    """
    match = re.search(r"(\d+)\+?\s*years?", text.lower())
    if match:
        return int(match.group(1))
    return 0


# -------------------------
# Experience scoring
# -------------------------
def compute_experience_score(resume_exp, job_exp):
    if job_exp == 0:
        return 1.0  # job didn't specify → don't penalize

    if resume_exp >= job_exp:
        return 1.0

    return resume_exp / job_exp


# -------------------------
# Fallback
# -------------------------
def empty_result():
    return {
        "final_score": 0.0,
        "skill_score": 0.0,
        "experience_score": 0.0,
        "matched_skills": [],
        "missing_skills": []
    }