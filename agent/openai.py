from openai import OpenAI
from config.settings import OPENAI_API_KEY, OPENAI_MODEL

client = OpenAI(api_key=OPENAI_API_KEY) if OPENAI_API_KEY else None

def call_openai(system_prompt: str, prompt: str): 
    if client is None:
        raise RuntimeError("OPENAI_API_KEY is not configured. Add it to your .env file.")

    response = client.chat.completions.create(
        model=OPENAI_MODEL,
        messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": prompt}
            ],
    )   

    return response.choices[0].message.content.strip()
