import requests
import json
from pathlib import Path

from config.settings import JOB_API_URL, JOB_EXTRACTION_MODE, RAPIDAPI_HOST, RAPIDAPI_KEY

HEADERS = {
    "X-RapidAPI-Key": RAPIDAPI_KEY,
    "X-RapidAPI-Host": RAPIDAPI_HOST,
}

def search_jobs(query: str, location: str = "india", limit: int = 5):
    print(f"[Tool] Searching jobs for: {query}")

    print(f"[Tool] JOB_EXTRACTION mode: '{JOB_EXTRACTION_MODE}'")
    
    if JOB_EXTRACTION_MODE.upper() == "DEV":
        print("[Tool] Using DEV mode - loading jobs from temp.json")
        return _load_jobs_from_temp_json(limit)

    if not RAPIDAPI_KEY:
        print("[Tool Error] RAPIDAPI_KEY is not configured.")
        return []

    params = {
        "query": query,
        "location": location,
    }

    try:
        response = requests.get(JOB_API_URL, headers=HEADERS, params=params, timeout=20)

        if response.status_code != 200:
            print(f"[Tool Error] API failed with status: {response.status_code}")
            return []

        data = response.json()

        jobs = []

        for job in data.get("data", [])[:limit]:
            jobs.append({
                "job_title": job.get("job_title"),
                "job_description": job.get("job_description"),
                "company": job.get("employer_name"),
                "apply_link": job.get("job_apply_link")
            })

        print(f"[Tool] Found {len(jobs)} jobs")
        return jobs

    except Exception as e:
        print(f"[Tool Exception] {str(e)}")
        return []


def _load_jobs_from_temp_json(limit: int):
    try:
        temp_json_path = Path(__file__).resolve().parent.parent / "temp.json"
        
        with open(temp_json_path, "r") as f:
            data = json.load(f)
        
        jobs = []
        
        for job in data.get("data", [])[:limit]:
            jobs.append({
                "job_title": job.get("job_title"),
                "job_description": job.get("job_description"),
                "company": job.get("employer_name"),
                "apply_link": job.get("job_apply_link")
            })
        
        print(f"[Tool] Loaded {len(jobs)} jobs from temp.json")
        return jobs
    
    except FileNotFoundError:
        print(f"[Tool Error] temp.json file not found at {temp_json_path}")
        return []
    except json.JSONDecodeError:
        print("[Tool Error] Failed to parse temp.json - invalid JSON format")
        return []
    except Exception as e:
        print(f"[Tool Exception] Error loading from temp.json: {str(e)}")
        return []
