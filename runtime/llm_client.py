# runtime/llm_client.py
import os, requests

OPENAI_BASE = os.getenv("OPENAI_BASE", "http://localhost:11434/v1")
MODEL = os.getenv("LLM_MODEL", "qwen2.5:1.5b-instruct")

def chat(messages, tools=None, use_tools_api=False):
    payload = {"model": MODEL, "messages": messages}
    if use_tools_api and tools:
        # Ollama’s OpenAI-compatible “tools” (works with some models)
        payload["tools"] = [{
            "type": "function",
            "function": {
                "name": t["name"],
                "description": t["description"],
                "parameters": t["parameters"]
            }
        } for t in tools]
    r = requests.post(f"{OPENAI_BASE}/chat/completions", json=payload, timeout=120)
    r.raise_for_status()
    return r.json()
