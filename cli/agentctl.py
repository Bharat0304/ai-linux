# cli/agentctl.py
import typer, requests, json
app = typer.Typer()

@app.command()
def run(text: str):
    r = requests.post("http://localhost:8848/run", json={"text": text}, timeout=300)
    r.raise_for_status()
    out = r.json()
    print(json.dumps(out, indent=2))

if __name__ == "__main__":
    app()
