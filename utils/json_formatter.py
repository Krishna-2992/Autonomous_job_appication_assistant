import json
import re

def format_json_response(response: str) -> dict:
    response = re.sub(r"```json|```", "", response).strip()
    try:
        # Attempt to parse the response as JSON
        return json.loads(response)
    except json.JSONDecodeError:
        # If parsing fails, return an empty dictionary or handle as needed
        print("Failed to parse JSON response.")
        return {}