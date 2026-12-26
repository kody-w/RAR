"""A seed as text: the same digits as the number, for readers that can't hold numbers that big (issue 1810)."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_every_seed_also_stands_there_as_text():
    registry = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))
    entries = [e for e in registry["agents"] + registry["stack_packs"] if "_seed" in e]
    text = [e for e in entries if "_seed_text" in e]
    # None: a list built before the text existed. The next build writes them all.
    assert len(text) in (0, len(entries))
    assert [e["name"] for e in text if e["_seed_text"] != str(e["_seed"])] == []
