import json
from pathlib import Path

FILE = Path.home() / ".gitpilot.json"

def load() -> dict:
    try:
        data = json.loads(FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def save(data: dict) -> None:
    FILE.write_text(json.dumps(data, indent=2), encoding="utf-8")


def renember(repo: str) -> None:
    data = load()
    recent = [r for r in data.get("recent", []) if r != repo]
    data["recent"] = [repo, *recent][:10]
    try:
        save(data)
    except OSError:
        pass