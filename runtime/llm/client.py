import requests

BASE = "http://localhost:11434/v1"
MODEL = "qwen2.5:1.5b-instruct"

def chat(messages, tools=None):
    payload = {
        "model": MODEL,
        "messages": messages
    }

    if tools:
        payload["tools"] = tools

    r = requests.post(f"{BASE}/chat/completions", json=payload, timeout=120)
    r.raise_for_status()
    return r.json()
