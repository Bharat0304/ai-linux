# runtime/toolbus.py
import json
from typing import List, Dict, Any
from .tools import REGISTRY, json_schemas, load_all_tools
from .llm.client import chat

# Ensure tools are loaded once when toolbus is imported
load_all_tools()

def plan_once(messages: List[Dict[str, str]]) -> Dict[str, Any]:
    # Ask LLM for a step; it may emit function/tool calls
    resp = chat(messages, tools_json_schema=json_schemas())
    return resp

def execute_tool_call(name: str, arguments_json: str) -> Dict[str, Any]:
    tool = REGISTRY[name]
    args = json.loads(arguments_json or "{}")
    parsed = tool.schema(**args)
    result = tool.func(parsed)
    return result
