import requests
from config import GROQ_API_KEY

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"


def ask_llm(prompt: str) -> str:

    # safety check
    if not GROQ_API_KEY:
        raise ValueError("GROQ_API_KEY not loaded from .env file")

    headers = {
        "Authorization": f"Bearer {GROQ_API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "llama-3.1-8b-instant",
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ],
        "temperature": 0.2
    }

    r = requests.post(GROQ_URL, headers=headers, json=data)

    
    print("STATUS:", r.status_code)
    print("RESPONSE:", r.text)

    r.raise_for_status()

    return r.json()["choices"][0]["message"]["content"]
