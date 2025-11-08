# runtime/tools/__init__.py
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Any, Dict, List, Type
from pydantic import BaseModel
import importlib
import pkgutil
import pathlib

@dataclass
class Tool:
    name: str
    schema: Type[BaseModel]
    func: Callable[[BaseModel], Any]
    requires_sudo: bool = False
    dangerous: bool = False
    description: str = ""  # optional: short, for LLM

REGISTRY: Dict[str, Tool] = {}

def register(tool: Tool) -> None:
    # last-one-wins so hot-reload works
    REGISTRY[tool.name] = tool

def load_all_tools() -> None:
    """
    Dynamically import all modules in this package so their
    module-level `register(...)` calls run and populate REGISTRY.
    Safe to call multiple times.
    """
    pkg_name = __name__  # "runtime.tools"
    pkg = importlib.import_module(pkg_name)
    pkg_path = pathlib.Path(__file__).parent

    for m in pkgutil.iter_modules([str(pkg_path)]):
        mod_name = f"{pkg_name}.{m.name}"
        if m.name == "__init__":
            continue
        importlib.import_module(mod_name)

def json_schemas() -> List[dict]:
    """
    Convert the registered tools into OpenAI/“function calling” schemas.
    """
    out: List[dict] = []
    for t in REGISTRY.values():
        schema = t.schema.model_json_schema()
        out.append({
            "type": "function",
            "function": {
                "name": t.name,
                "description": t.description or schema.get("title", t.name),
                "parameters": schema
            }
        })
    return out
