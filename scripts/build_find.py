#!/usr/bin/env python3
"""What RAR's front page answers from: api/v1/find.json. scripts/build_static_api.py writes it with the rest of the API.

One row per agent and stack that can still be added, from registry.json. From state/asks.json come one plain sentence for
a person (say), what they'll need (needs), and the words people use for it (asks), and for the catalog's own words (say). find.js reads the file in the browser: there is no server, and nothing typed leaves the page.

Six facts travel with a row, because an answer without them would mislead:
  stuck       it can't run in today's Brainstem, and why. It is never the answer.
  elsewhere   RAR only points to it. The real one lives in another library, for the programs named there.
  made_up     it shows the idea on made-up data, not on yours.
  built_in    every Brainstem already has it.
  alone       any AI can use it with no Brainstem: the folder it takes.
  opens       a stack that puts nothing into a Brainstem: what its button does instead, and where it leads."""
import json
import re
from pathlib import Path

from tools.build_agent_pages import ALL_MADE_UP, alone, first_sentence, needs_of, where

ROOT = Path(__file__).resolve().parent.parent
ASKS = ROOT / "state" / "asks.json"
MADE_UP = re.compile(r"\b(synthetic|made-up|fictional|simulat\w+|mock)\b", re.I)


def rows(registry, asks):
    def said(name):
        """The plain sentence for a person, what they'll need, why it can't run today (stuck), and the words people use for it."""
        a = asks["cards"].get(name, {})
        return {k: a[k] for k in ("say", "needs", "stuck", "asks") if a.get(k)}
    for a in sorted(registry["agents"], key=lambda a: a["name"]):
        if a.get("type") == "stub":
            continue
        source = a.get("source") or {}
        if source.get("upstream_removed"):
            continue
        row = {"name": a["name"], "kind": "agent", "title": a["display_name"], "what": first_sentence(a["description"]),
               "does": a["description"], "tags": a.get("tags", []), "page": f"a/{a['name']}/", **said(a["name"])}
        if needs_of(a, row):
            row["needs"] = needs_of(a, row)
        if source.get("aggregated"):
            row["elsewhere"] = {"at": source["source_name"], "url": source["upstream_url"], "for": a.get("platforms", []), "say": where(a)}
        if source.get("source_id") in ALL_MADE_UP or MADE_UP.search(a["description"]):
            row["made_up"] = True
        if a["name"] in asks["built_in"]:
            row["built_in"] = True
        if alone(a["name"]) and "elsewhere" not in row:
            row["alone"] = alone(a["name"])
        yield row
    for p in sorted(registry.get("stack_packs", []), key=lambda p: p["name"]):
        if p.get("status") != "retired" and p.get("_verified"):
            yield {"name": p["name"], "kind": "stack", "title": p["display_name"], "what": first_sentence(p["purpose"]),
                   "does": p["purpose"], "tags": [], "adds": p["adds"], **({"opens": p["opens"]} if "opens" in p else {}),
                   "page": f"a/{p['name']}/", **said(p["name"])}


def build(registry):
    asks = json.loads(ASKS.read_text(encoding="utf-8")) if ASKS.is_file() else {"cards": {}, "built_in": [], "rar": [], "already": [], "not_yet": [], "say": {}}
    # An AI may read only the beginning of a long file. So what RAR has itself comes first, and what only find.js needs comes last.
    cards = sorted(rows(registry, asks), key=lambda c: "elsewhere" in c)
    words = {c["name"]: {k: c.pop(k) for k in ("does", "tags", "asks") if k in c} for c in cards}
    return {"schema": "rar-find/1.0", "about": "What somebody can ask RAR for, and what answers. RAR's own agents and stacks come first, then "
            "those that it only points to (elsewhere). find.js reads this file; so can any AI.",
            "generated": registry["generated_at"], "cards": cards, "rar": asks["rar"], "already": asks["already"], "not_yet": asks["not_yet"],
            "words": words, "say": asks["say"]}
