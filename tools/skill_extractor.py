from openai import OpenAI
from config.settings import OPENAI_API_KEY

import json
import re

client = OpenAI(api_key=OPENAI_API_KEY)


def extract_skills(description: str):
    print("[Tool] Extracting skills...")

    prompt = f"""
Extract ONLY technical skills from the job description.

STRICT RULES:
- Output MUST be a valid JSON array
- No markdown (no ```json)
- No explanation
- No text outside JSON
- Combine multi-word skills (e.g., "Machine Learning")

Example:
["Python", "Docker", "AWS"]

Job Description:
{description}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You return only raw JSON."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        raw_output = response.choices[0].message.content.strip()

        # 🧹 CLEAN STEP (critical)
        cleaned_output = clean_json(raw_output)

        skills = json.loads(cleaned_output)

        if not isinstance(skills, list):
            raise ValueError("Output is not a list")

        skills = normalize_skills(skills)

        print(f"[Tool] Extracted {len(skills)} skills")
        return skills

    except Exception as e:
        print(f"[Skill Extractor Error] {e}")
        return []


def clean_json(text: str):
    # Remove markdown fences if present
    text = re.sub(r"```json|```", "", text).strip()

    # Extract JSON array if extra text exists
    match = re.search(r"$begin:math:display$\.\*$end:math:display$", text, re.DOTALL)
    if match:
        return match.group(0)

    return text


def normalize_skills(skills):
    normalized = set()

    for skill in skills:
        if not isinstance(skill, str):
            continue

        skill = skill.strip()
        skill = skill.replace("-", " ")
        skill = skill.title()

        normalized.add(skill)

    return list(normalized)