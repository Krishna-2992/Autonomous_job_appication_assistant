import re
import json
from openai import OpenAI
from config.settings import DEFAULT_RESUME_PATH, OPENAI_API_KEY
from datetime import date

client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None


def parse_resume(file_path=None):
    print("[Tool] Parsing resume...")
    target_path = file_path or DEFAULT_RESUME_PATH

    try:
        with open(target_path, "r") as f:
            latex_text = f.read()

        cleaned_text = clean_latex(latex_text)

        structured_data = extract_resume_entities(cleaned_text)
        structured_data["raw_text"] = cleaned_text

        return structured_data

    except Exception as e:
        print(f"[Resume Parser Error] {e}")
        return {
            "skills": [],
            "experience": "",
            "education": ""
        }


# -------------------------
# Step 1: Clean LaTeX
# -------------------------
def clean_latex(text: str):
    # Remove LaTeX commands like \section{}, \textbf{}
    text = re.sub(r"\\[a-zA-Z]+\{.*?\}", "", text)

    # Remove remaining commands
    text = re.sub(r"\\[a-zA-Z]+", "", text)

    # Remove special symbols
    text = re.sub(r"[{}$]", "", text)

    # Normalize whitespace
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# -------------------------
# Step 2: Extract structured info
# -------------------------
def extract_resume_entities(text: str):
    today = date.today()
    if client is None:
        return {
            "skills": [],
            "experience": "",
            "domain": "",
            "education": "",
        }

    prompt = f"""
Extract structured information from the resume.
Today's date: {today}

STRICT RULES:
- Output MUST be valid JSON
- No markdown
- No explanation

Schema:
{{
  "skills": [list of technical skills],
  "experience": "Total numbers of years of relevant experience",
  "domain": "primary industry/domain",
  "education": "highest relevant degree"
}}

Resume:
{text}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-5.4",
            messages=[
                {"role": "system", "content": "You extract structured resume data."},
                {"role": "user", "content": prompt}
            ],
            temperature=0
        )

        raw_output = response.choices[0].message.content.strip()

        cleaned = clean_json(raw_output)

        data = json.loads(cleaned)

        # Safety checks
        if "skills" not in data:
            data["skills"] = []

        return data

    except Exception as e:
        print(f"[Resume Extraction Error] {e}")
        return {
            "skills": [],
            "experience": "",
            "education": ""
        }


# -------------------------
# JSON cleaner (reuse idea)
# -------------------------
def clean_json(text: str):
    text = re.sub(r"```json|```", "", text).strip()

    match = re.search(r"\{.*\}", text, re.DOTALL)
    if match:
        return match.group(0)

    return text
