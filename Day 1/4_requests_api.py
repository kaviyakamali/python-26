import requests
import os
import json

url = "https://api.groq.com/openai/v1/chat/completions"

headers = {
    "Authorization": f"Bearer {os.environ['GROQ_API_KEY']}",
    "Content-Type": "application/json"
}

payload = {
    "model": "qwen/qwen3.8-27b",
    "messages": [
        {
            "role": "system",
            "content": "You are a AI tutor."
        },
        {
            "role": "user",
            "content": "Explain Transformer in Simple terms."
        }
    ]
}

response = requests.post(
    url,
    headers=headers,
    json=payload,
    timeout=120
)

print("HTTP Status Code:", response.status_code)

print(json.dumps(response.json(), indent=4))

response.raise_for_status()