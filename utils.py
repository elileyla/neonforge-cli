import json
from pathlib import Path

PRESET_FILE = Path("presets.json")


def build_banner(text: str) -> str:
    edge = "✦" * (len(text) + 8)
    return f"{edge}\n✦✦  {text.upper()}  ✦✦\n{edge}"


def load_presets():
    if PRESET_FILE.exists():
        return json.loads(PRESET_FILE.read_text(encoding="utf-8"))
    return {}


def save_presets(presets):
    PRESET_FILE.write_text(json.dumps(presets, indent=2), encoding="utf-8")
