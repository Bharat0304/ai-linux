# runtime/main.py
import json
from typing import List, Dict
from .toolbus import plan_once, execute_tool_call
from .tools import REGISTRY  # optional, for debugging

SYSTEM_PROMPT = "You are a local Linux agent. Prefer calling tools. Ask before sudo; verify results."

def handle_prompt(user_text: str) -> str:
    messages: List[Dict[str, str]] = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": user_text},
    ]
    while True:
        resp = plan_once(messages)
        msg = resp["choices"][0]["message"]

        # If the model decided to call tools
        if "tool_calls" in msg and msg["tool_calls"]:
            for call in msg["tool_calls"]:
                name = call["function"]["name"]
                args_json = call["function"]["arguments"]
                result = execute_tool_call(name, args_json)
                messages.append({
                    "role": "tool",
                    "name": name,
                    "content": json.dumps(result),
                })
            # loop again so model can observe tool outputs
            continue

        # No more tool calls → final answer
        return msg.get("content", "")
