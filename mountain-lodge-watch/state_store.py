import json
from pathlib import Path

STATE_PATH = Path(__file__).parent / "state.json"


def load_state(path: Path = STATE_PATH) -> set[str]:
    if not path.exists():
        return set()
    return set(json.loads(path.read_text(encoding="utf-8")))


def save_state(keys: set[str], path: Path = STATE_PATH) -> None:
    path.write_text(json.dumps(sorted(keys), ensure_ascii=False, indent=2), encoding="utf-8")
