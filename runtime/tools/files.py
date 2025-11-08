# runtime/tools/files.py
from pydantic import BaseModel, Field
from . import register, Tool

class CreateFileArgs(BaseModel):
    path: str = Field(description="absolute file path")
    content: str = Field(description="text content to write")

def create_file(args: CreateFileArgs):
    with open(args.path, "w", encoding="utf-8") as f:
        f.write(args.content)
    return {"ok": True, "path": args.path, "bytes": len(args.content.encode("utf-8"))}

register(Tool(
    name="create_file",
    schema=CreateFileArgs,
    func=create_file,
    description="Create a file at a given path with provided text content."
))
