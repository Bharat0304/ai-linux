# api/server.py
from fastapi import FastAPI
from pydantic import BaseModel
from runtime.main import handle_prompt

app = FastAPI()

class Prompt(BaseModel):
    text: str

@app.post("/run")
def run(p: Prompt):
    return handle_prompt(p.text)
