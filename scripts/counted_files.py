#!/usr/bin/env python3
"""Every agent.py and every card as a file on a GitHub release, so that GitHub counts each download.

The AIBAST library does the same for its agents: the bytes live on a rolling release, not on GitHub Pages.
A file's name holds the fingerprint of what is in it, so a file never changes, and a new version is a new
file with a count of its own. fetch_download_counts.py adds the versions up.

  agents  agent-downloads   rar_<publisher>_<slug>__<fingerprint>_agent.py       the bytes in registry.json
  cards   card-downloads    <publisher>-<slug>__<fingerprint>.card.html          opens offline, carries its files

A page may link to a file here only when api/v1/stats/downloads.json lists it. A release holds at most 1000
files, so the next one is agent-downloads-2, and only that list knows which.

  python scripts/counted_files.py stage --have there.tsv --out dist/counted [--most 300]
      there.tsv: one line per file that is already published, "<release>\\t<file>". Writes what is missing
      into dist/counted/<release>/.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SHELVES = {"agents": "agent-downloads", "cards": "card-downloads"}
ROOM = 990                      # GitHub stops at 1000 files on one release
COUNTED = re.compile(r"^(?P<stem>[A-Za-z0-9._-]+?)__(?P<print>[0-9a-f]{12})(?P<end>_agent\.py|\.card\.html)$")


def agent_file(agent: dict) -> str | None:
    """The file name of an agent's current bytes, or None for one whose bytes aren't here (a private stub)."""
    name, sha = agent.get("_install_filename") or "", agent.get("_sha256") or ""
    if not name.endswith("_agent.py") or not re.fullmatch(r"[0-9a-f]{64}", sha) or agent.get("_stub_sha256"):
        return None
    return f"{name[:-len('_agent.py')]}__{sha[:12]}_agent.py"


def card_file(card: dict) -> str | None:
    """The file name of a card. The fingerprint is of what the card carries, not of the page around it:
    a pressed card stays as it is when the page that shows it gets better."""
    if not card.get("verified") or not card.get("files"):
        return None
    carries = "".join(f"{p} {sha}\n" for p, sha in sorted(card["files"].items()))
    stem = re.sub(r"[^A-Za-z0-9._-]+", "-", card["name"]).strip("-")
    return f"{stem}__{hashlib.sha256(carries.encode()).hexdigest()[:12]}.card.html"


def shelf(kind: str, have: dict[str, set]) -> str:
    """The first release of this kind with room."""
    n, tag = 1, SHELVES[kind]
    while len(have.get(tag, ())) >= ROOM:
        n += 1
        tag = f"{SHELVES[kind]}-{n}"
    return tag


def is_shelf(tag: str) -> bool:
    return bool(re.fullmatch(r"(?:%s)(?:-\d+)?" % "|".join(SHELVES.values()), tag or ""))


def press(card: dict, page: str) -> bytes:
    sys.path[:0] = [str(ROOT / "cards"), str(ROOT)]
    import rar_card
    html = rar_card.cartridge(page, card, {p: (ROOT / p).read_bytes() for p in card["files"]})
    if rar_card.read_cartridge(html)["card"]["seed"] != card["seed"]:
        raise SystemExit(f"{card['name']}: the pressed card reads back as another one")
    return html


def stage(have: dict[str, set], out: Path, most: int) -> tuple[int, int]:
    """Write what is missing, agents first. -> (written, still missing)"""
    there = {f for files in have.values() for f in files}
    have = {tag: set(files) for tag, files in have.items()}
    agents = json.loads((ROOT / "registry.json").read_text(encoding="utf-8"))["agents"]
    cards = json.loads((ROOT / "api/v1/cards.json").read_text(encoding="utf-8"))["cards"]
    missing = [(k, name, x) for k, xs, named in (("agents", agents, agent_file), ("cards", cards, card_file))
               for x in xs for name in [named(x)] if name and name not in there]
    names = [name for _, name, _ in missing]
    if len(set(names)) != len(names):
        raise SystemExit("two files would have the same name and share one count")
    page = (ROOT / "cards/index.html").read_text(encoding="utf-8")
    for kind, name, x in missing[:most]:
        if kind == "agents":
            data = (ROOT / x["_file"]).read_bytes()
            if hashlib.sha256(data).hexdigest() != x["_sha256"]:
                raise SystemExit(f"{x['name']}: the file isn't the one the registry lists")
        else:
            data = press(x, page)
        tag = shelf(kind, have)
        have.setdefault(tag, set()).add(name)
        (out / tag).mkdir(parents=True, exist_ok=True)
        (out / tag / name).write_bytes(data)
    return min(most, len(missing)), max(0, len(missing) - most)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("do", choices=["stage"])
    ap.add_argument("--have", type=Path, required=True)
    ap.add_argument("--out", type=Path, required=True)
    ap.add_argument("--most", type=int, default=300)
    a = ap.parse_args(argv)
    have: dict[str, set] = {}
    for line in a.have.read_text(encoding="utf-8").splitlines():
        tag, _, name = line.partition("\t")
        if name:
            have.setdefault(tag, set()).add(name)
    wrote, left = stage(have, a.out, a.most)
    print(f"{wrote} new files are ready, {left} wait for the next run.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
