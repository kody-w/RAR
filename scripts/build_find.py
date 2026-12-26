#!/usr/bin/env python3
"""What RAR's front page answers from: api/v1/find.json. scripts/build_static_api.py writes it with the rest of the API.

One row per agent and stack that can still be added, from registry.json. From state/asks.json come one plain sentence for
a person (say), what they'll need (needs), and the words people use for it (asks), and for the catalog's own words (say). find.js reads the file in the browser: there is no server, and nothing typed leaves the page.

Five facts travel with a row, because an answer without them would mislead:
  stuck       it can't run in today's Brainstem, and why. It is never the answer.
  elsewhere   RAR only points to it. The real one lives in another library, for the programs named there.
  made_up     it shows the idea on made-up data, not on yours.
  built_in    every Brainstem already has it.
  opens       a stack that puts nothing into a Brainstem: what its button does instead, and where it leads."""
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ASKS = ROOT / "state" / "asks.json"
# Every one of this library's 95 agents says in its own file that its data is made up (read on 26 December 2026).
ALL_MADE_UP = {"aibast-agents-library"}
MADE_UP = re.compile(r"\b(synthetic|made-up|fictional|simulat\w+|mock)\b", re.I)


def first_sentence(text, most=150):
    """The first sentence, cut at a word when it runs on."""
    text = re.sub(r"\s+", " ", text or "").strip()
    one = re.split(r"(?<=[.!?])\s+(?=[A-Z\"'(])", text)[0]
    return one if len(one) <= most else one[:most].rsplit(" ", 1)[0].rstrip(" ,;:(\u2014-") + "\u2026"


def rows(registry, asks, cards):
    def said(name):
        """The plain sentence for a person, what they'll need, why it can't run today (stuck), and the words people use for it."""
        a = asks["cards"].get(name, {})
        return {k: a[k] for k in ("say", "needs", "stuck", "asks") if a.get(k)}
    carded = {c["name"] for c in cards if c["kind"] == "stack"}
    for a in sorted(registry["agents"], key=lambda a: a["name"]):
        if a.get("type") == "stub":
            continue
        source = a.get("source") or {}
        row = {"name": a["name"], "kind": "agent", "title": a["display_name"], "what": first_sentence(a["description"]),
               "does": a["description"], "tags": a.get("tags", []), "page": f"a/{a['name']}/", **said(a["name"])}
        if source.get("aggregated"):
            row["elsewhere"] = {"at": source["source_name"], "url": source["upstream_url"], "for": a.get("platforms", [])}
        if source.get("source_id") in ALL_MADE_UP or MADE_UP.search(a["description"]):
            row["made_up"] = True
        if a["name"] in asks["built_in"]:
            row["built_in"] = True
        yield row
    for p in sorted(registry.get("stack_packs", []), key=lambda p: p["name"]):
        if p.get("status") != "retired" and p.get("_verified") and p["name"] in carded:
            yield {"name": p["name"], "kind": "stack", "title": p["display_name"], "what": first_sentence(p["purpose"]),
                   "does": p["purpose"], "tags": [], "adds": p["adds"], **({"opens": p["opens"]} if "opens" in p else {}),
                   "page": f"https://github.com/kody-w/RAR/tree/main/{p['path']}#readme",
                   **said(p["name"])}


def build(registry, cards):
    asks = json.loads(ASKS.read_text(encoding="utf-8")) if ASKS.is_file() else {"cards": {}, "built_in": [], "already": [], "not_yet": [], "say": {}}
    return {"schema": "rar-find/1.0", "about": "What somebody can ask RAR for, and what answers. find.js reads this file; so can any AI.",
            "generated": registry["generated_at"], "cards": list(rows(registry, asks, cards)),
            "already": asks["already"], "not_yet": asks["not_yet"], "say": asks["say"]}
