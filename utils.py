import os

import requests
from dotenv import load_dotenv

from tools import tools

load_dotenv()

AI_KEY = os.environ.get("AI_KEY")
# AI_URL = "https://api.provod.ai/v1/chat/completions"
AI_URL = "https://gptunnel.ru/v1/chat/completions"


def ask_llm(messages):
    resp = requests.post(
        AI_URL,
        headers={
            "Authorization": f"Bearer {AI_KEY}"
        },
        json={
            "model": "glm-5.3-flash",
            "messages": messages,
            "tools": tools,
            "temperature": 0,
            "tool_choice": "auto"
        }
    )
    data = resp.json()

    if len(data["choices"]) < 1:
        return None, None

    message = data["choices"][0]["message"]

    return message["content"], message.get("tool_calls")
