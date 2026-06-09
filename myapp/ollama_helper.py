import requests

def generate_reply(email_text, tone):

    prompt = f"""
You are a customer support email assistant.

Tone: {tone}

Customer Email:
{email_text}

Instructions:
- Be polite
- Be concise
- Respond professionally
- Return only the email reply

Reply:
"""

    response = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "qwen2.5:1.5b",
            "prompt": prompt,
            "stream": False,
        },
        timeout=120
    )

    return response.json()["response"]