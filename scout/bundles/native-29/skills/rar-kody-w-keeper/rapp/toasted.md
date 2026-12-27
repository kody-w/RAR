---
name: "rar-kody-w-keeper"
description: "Keeps the list of everything the person asked for, so nothing is forgotten. Use it whenever someone asks what is open, what is left, what was asked, what was done, or wants to add, close or sort an ask. It is the only source for those answers: never answer them from memory. ask='open': what is not sorted and what is open, oldest first (the AI asks this at the start of every turn). ask='left': the same list in plain words for the person. ask='add': keep a new ask (needs words; from_message when it came from an unsorted message). ask='not_an_ask': mark an unsorted message as not an ask (needs id and why). ask='close': close an ask (needs id and evidence a person can open: a link, a file path, a count from a run; 'done' is refused). ask='note': say what is still left on an open ask (needs id and left). ask='told': the AI says what it did this turn (needs words). ask='weakness': keep a named AI weakness and its remedy (needs words and remedy). ask='by_hand': keep a step the AI did by hand (needs words, and wanted: the agent action it should become). ask='owed': hand steps that are not an agent action yet. ask='became': a hand step is now an agent action (needs id like h2 and evidence). ask='hand_over': the whole open state as one record, for another chat to take over. ask='absorb': take in another Keeper's record (needs source: the path of its record folder or of a hand_over file). ask='decided': keep one decision and its reason in plain words (needs words, and why), so the reasoning outlives the AI's own memory of it. ask='resume': everything an AI needs to carry on with no memory of its earlier thinking (after a sign-in change, a new chat or a summary): the last things told, the decisions and why, open asks, owed hand steps. Changes nothing. It deletes nothing and sends nothing anywhere."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/keeper_agent", "rar_sha256": "06e45d3960d8e9852331efcb9a0358a1069ef18933f881f8157598b5addf8bab", "source_kind": "rar-agent", "source_commit": "22f3608dbb8587c74aa14a82951553ff83fb11df", "version": "1.0.1", "author": "Wildhaven Homes LLC (Airaptr)", "tags": ["keeper", "asks", "memory", "handover", "owner"]}
---

Keeper: holds everything the person asked for, so the AI doing the work cannot forget it.

Why it exists: an AI in a long chat forgets older asks when a newer job is in hand, and then says "done" from memory.
The remedy is to keep the list OUTSIDE the AI, in a Brainstem the AI must ask every turn and the person can ask too.

The record is plain files in one folder (KEEPER_HOME, default: the brainstem data folder, keeper/):
  inbox.jsonl   every message the person typed, word for word, written by a hook the moment it is sent (never by the AI)
  asks.json     the asks: open or closed, the evidence that closed each, and what the AI said it did each turn

Rules the AI cannot talk its way around:
  - a message the AI has not sorted counts as OPEN. Sorting is: add it as an ask, or mark it not an ask with a reason.
  - an ask closes only with evidence a person can open (a link, a file, a count from a run). "done" is not evidence.
  - nothing is ever deleted. A closed ask stays, with its evidence.

Taking work over: "hand_over" gives the whole open state as one record; "absorb" takes another Keeper's record in, so a
new chat picks up another chat's work with nothing lost. Work the AI did by hand is kept with "by_hand" until it
"became" an agent's action: the count of hand steps still owed may only go down.

One file, standard library only. It knows nothing about who calls it.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "ask": {
      "description": "What to do. 'open' when unsure.",
      "enum": [
        "open",
        "left",
        "add",
        "not_an_ask",
        "close",
        "note",
        "told",
        "weakness",
        "by_hand",
        "owed",
        "became",
        "hand_over",
        "absorb",
        "decided",
        "resume"
      ],
      "type": "string"
    },
    "evidence": {
      "description": "For close: what a person can open to see it is finished: a link, a file path, or a count from a run.",
      "type": "string"
    },
    "from_message": {
      "description": "For add: the unsorted message id (like m12) this ask came from, so it counts as sorted.",
      "type": "string"
    },
    "id": {
      "description": "An ask id like a3, or an unsorted message id like m12.",
      "type": "string"
    },
    "left": {
      "description": "For note: what is still left to do on this ask, in plain words.",
      "type": "string"
    },
    "limit": {
      "description": "For open and left: how many to show. Default 12.",
      "type": "integer"
    },
    "remedy": {
      "description": "For weakness: what now stops it (for example: a hook that asks the Keeper every turn).",
      "type": "string"
    },
    "source": {
      "description": "For absorb: the path of another Keeper's record folder, or of a file made by hand_over.",
      "type": "string"
    },
    "wanted": {
      "description": "For by_hand: the agent action this hand step should become, in plain words.",
      "type": "string"
    },
    "why": {
      "description": "For not_an_ask: why this message asks for nothing (for example: a thank you, or a go-ahead for an ask already kept).",
      "type": "string"
    },
    "words": {
      "description": "For add: the ask in the person's own words. For told: what was done this turn. For weakness: its name.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `keeper_agent.py` and embedded as the fenced Python below (sha256 06e45d3960d8e985…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `keeper_agent.py` first:

```bash
python3 keeper_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 keeper_agent.py   # or on stdin
python3 keeper_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/keeper_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/keeper_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/keeper_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""Keeper: holds everything the person asked for, so the AI doing the work cannot forget it.

Why it exists: an AI in a long chat forgets older asks when a newer job is in hand, and then says "done" from memory.
The remedy is to keep the list OUTSIDE the AI, in a Brainstem the AI must ask every turn and the person can ask too.

The record is plain files in one folder (KEEPER_HOME, default: the brainstem data folder, keeper/):
  inbox.jsonl   every message the person typed, word for word, written by a hook the moment it is sent (never by the AI)
  asks.json     the asks: open or closed, the evidence that closed each, and what the AI said it did each turn

Rules the AI cannot talk its way around:
  - a message the AI has not sorted counts as OPEN. Sorting is: add it as an ask, or mark it not an ask with a reason.
  - an ask closes only with evidence a person can open (a link, a file, a count from a run). "done" is not evidence.
  - nothing is ever deleted. A closed ask stays, with its evidence.

Taking work over: "hand_over" gives the whole open state as one record; "absorb" takes another Keeper's record in, so a
new chat picks up another chat's work with nothing lost. Work the AI did by hand is kept with "by_hand" until it
"became" an agent's action: the count of hand steps still owed may only go down.

One file, standard library only. It knows nothing about who calls it.
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/keeper_agent",
    "version": "1.0.1",
    "display_name": "Keeper",
    "description": "Keeps every ask the person makes, word for word, outside the chat: an ask closes only with evidence, hand work is counted until it becomes an agent, decisions keep their reason, and one chat can hand its open state to another.",
    "author": "Wildhaven Homes LLC (Airaptr)",
    "license": "PolyForm-Noncommercial-1.0.0; commercial use needs a licence: https://github.com/airaptr/owner-keeper/blob/main/COMMERCIAL.md",
    "tags": ["keeper", "asks", "memory", "handover", "owner"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"ask": "open"}},
}

import datetime, json, os, re, sys, tempfile
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        class BasicAgent:
            def __init__(self, name=None, metadata=None): self.name, self.metadata = name, metadata

NOT_EVIDENCE = {"done", "fixed", "ok", "yes", "works", "working", "complete", "completed", "finished", "verified",
                "shipped", "merged", "it works", "all good", "see above", "trust me", "tested"}
SHOWS = re.compile(r"(https?://|/|\.\w{1,5}\b|\d+ of \d+|#\d+|\b[0-9a-f]{7,}\b)", re.I)


def _home():
    if os.environ.get("KEEPER_HOME"):
        return Path(os.path.expanduser(os.environ["KEEPER_HOME"]))
    try:                                   # inside a hatched brainstem: beside the person's memory, so it travels with their repo
        import local_storage
        return Path(local_storage._DATA_DIR) / "keeper"
    except Exception:
        return Path(os.path.expanduser("~/.owner-keeper/record"))


def _now():
    return datetime.datetime.now().astimezone().isoformat(timespec="seconds")


def _load():
    p = _home() / "asks.json"
    try:
        d = json.loads(p.read_text())
    except Exception:
        d = {}
    d.setdefault("asks", []); d.setdefault("turns", []); d.setdefault("sorted", {}); d.setdefault("weaknesses", []); d.setdefault("hand", []); d.setdefault("absorbed", []); d.setdefault("decisions", [])
    return d


def _save(d):
    h = _home(); h.mkdir(parents=True, exist_ok=True)
    fd, tmp = tempfile.mkstemp(dir=str(h), suffix=".tmp")
    with os.fdopen(fd, "w") as f:
        json.dump(d, f, indent=1, ensure_ascii=False)
    os.replace(tmp, h / "asks.json")


def _inbox():
    out = []
    try:
        for i, line in enumerate((_home() / "inbox.jsonl").read_text().splitlines()):
            try:
                r = json.loads(line); r["id"] = "m%d" % (i + 1); out.append(r)
            except Exception:
                pass
    except Exception:
        pass
    return out


def _short(s, n=220):
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    return s if len(s) <= n else s[: n - 1] + "…"


def _evidence_ok(e):
    e = (e or "").strip()
    if len(e) < 12 or e.lower().strip(" .!") in NOT_EVIDENCE:
        return False
    return bool(SHOWS.search(e))


def _state(d):
    unsorted = [m for m in _inbox() if m["id"] not in d["sorted"]]
    opened = sorted([a for a in d["asks"] if not a.get("closed")], key=lambda a: a.get("since", ""))
    return unsorted, opened


def _open(d, limit):
    unsorted, opened = _state(d)
    last = d["turns"][-1] if d["turns"] else None
    return {"ok": True, "state": "open_list",
            "unsorted_messages": [{"id": m["id"], "at": m.get("at"), "words": _short(m.get("words"), 400)} for m in unsorted[:limit]],
            "unsorted_count": len(unsorted),
            "open_asks": [{"id": a["id"], "since": a.get("since"), "words": _short(a["words"]), "left": _short(a.get("left"), 160)} for a in opened[:limit]],
            "open_count": len(opened), "closed_count": sum(1 for a in d["asks"] if a.get("closed")),
            "last_turn": last,
            "weaknesses": [w["name"] for w in d["weaknesses"]],
            "hand_steps_owed": sum(1 for h in d["hand"] if not h.get("became")),
            "do": ("Sort each unsorted message first (ask=add with from_message, or ask=not_an_ask with its id and why). "
                   "Then work the oldest open ask you are not blocked on. Before you stop, ask=told with what you did."),
            "summary": "%d message(s) not yet sorted, %d ask(s) open (oldest since %s), %d closed with evidence." % (
                len(unsorted), len(opened), opened[0].get("since", "?")[:10] if opened else "none", sum(1 for a in d["asks"] if a.get("closed")))}


class KeeperAgent(BasicAgent):
    def __init__(self):
        self.name = "Keeper"
        self.metadata = {
            "name": self.name,
            "description": ("Keeps the list of everything the person asked for, so nothing is forgotten. Use it whenever someone asks what is "
                            "open, what is left, what was asked, what was done, or wants to add, close or sort an ask. It is the only source "
                            "for those answers: never answer them from memory. ask='open': what is not sorted and what is open, oldest first "
                            "(the AI asks this at the start of every turn). ask='left': the same list in plain words for the person. "
                            "ask='add': keep a new ask (needs words; from_message when it came from an unsorted message). "
                            "ask='not_an_ask': mark an unsorted message as not an ask (needs id and why). "
                            "ask='close': close an ask (needs id and evidence a person can open: a link, a file path, a count from a run; "
                            "'done' is refused). ask='note': say what is still left on an open ask (needs id and left). "
                            "ask='told': the AI says what it did this turn (needs words). "
                            "ask='weakness': keep a named AI weakness and its remedy (needs words and remedy). "
                            "ask='by_hand': keep a step the AI did by hand (needs words, and wanted: the agent action it should become). "
                            "ask='owed': hand steps that are not an agent action yet. ask='became': a hand step is now an agent action (needs id like h2 and evidence). "
                            "ask='hand_over': the whole open state as one record, for another chat to take over. "
                            "ask='absorb': take in another Keeper's record (needs source: the path of its record folder or of a hand_over file). "
                            "ask='decided': keep one decision and its reason in plain words (needs words, and why), so the reasoning outlives the AI's own memory of it. "
                            "ask='resume': everything an AI needs to carry on with no memory of its earlier thinking (after a sign-in change, a new chat or a summary): the last things told, the decisions and why, open asks, owed hand steps. Changes nothing. "
                            "It deletes nothing and sends nothing anywhere."),
            "parameters": {"type": "object", "properties": {
                "ask": {"type": "string", "enum": ["open", "left", "add", "not_an_ask", "close", "note", "told", "weakness", "by_hand", "owed", "became", "hand_over", "absorb", "decided", "resume"],
                        "description": "What to do. 'open' when unsure."},
                "words": {"type": "string", "description": "For add: the ask in the person's own words. For told: what was done this turn. For weakness: its name."},
                "id": {"type": "string", "description": "An ask id like a3, or an unsorted message id like m12."},
                "from_message": {"type": "string", "description": "For add: the unsorted message id (like m12) this ask came from, so it counts as sorted."},
                "evidence": {"type": "string", "description": "For close: what a person can open to see it is finished: a link, a file path, or a count from a run."},
                "left": {"type": "string", "description": "For note: what is still left to do on this ask, in plain words."},
                "why": {"type": "string", "description": "For not_an_ask: why this message asks for nothing (for example: a thank you, or a go-ahead for an ask already kept)."},
                "remedy": {"type": "string", "description": "For weakness: what now stops it (for example: a hook that asks the Keeper every turn)."},
                "wanted": {"type": "string", "description": "For by_hand: the agent action this hand step should become, in plain words."},
                "source": {"type": "string", "description": "For absorb: the path of another Keeper's record folder, or of a file made by hand_over."},
                "limit": {"type": "integer", "description": "For open and left: how many to show. Default 12."}},
                "required": []}}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kw):
        try:
            return json.dumps(self._do(**kw), ensure_ascii=False)
        except Exception as e:
            return json.dumps({"ok": False, "state": "error", "summary": "Keeper could not do that: %s" % e})

    def _do(self, ask="open", words="", id="", from_message="", evidence="", left="", why="", remedy="", wanted="", source="", limit=12, **_):
        d = _load(); ask = (ask or "open").strip().lower(); limit = int(limit or 12)
        find = lambda i: next((a for a in d["asks"] if a["id"] == (i or "").strip().lower()), None)
        if ask in ("open", "left"):
            r = _open(d, limit)
            if ask == "left":
                r["state"] = "left"
                r["do"] = "Read the open asks to the person, oldest first, in plain words, with what is left on each. Say the counts."
            return r
        if ask == "add":
            if len((words or "").split()) < 3:
                return {"ok": False, "state": "refused", "summary": "Refused: an ask needs the person's own words (at least three). Nothing was kept."}
            msg = next((m for m in _inbox() if m["id"] == from_message), None) if from_message else None
            a = {"id": "a%d" % (len(d["asks"]) + 1), "since": (msg or {}).get("at") or _now(), "words": words.strip(), "from_message": from_message or "", "added": _now()}
            d["asks"].append(a)
            if msg:
                d["sorted"][msg["id"]] = {"as": a["id"], "at": _now()}
            _save(d)
            return {"ok": True, "state": "kept", "id": a["id"], "summary": "Kept as %s, open since %s." % (a["id"], a["since"][:10])}
        if ask == "not_an_ask":
            m = next((m for m in _inbox() if m["id"] == (id or "").strip().lower()), None)
            if not m:
                return {"ok": False, "state": "refused", "summary": "Refused: there is no message %r in the inbox." % id}
            if len((why or "").split()) < 3:
                return {"ok": False, "state": "refused", "summary": "Refused: say why %s asks for nothing (at least three words). It stays unsorted." % m["id"]}
            d["sorted"][m["id"]] = {"as": "not an ask", "why": why.strip(), "at": _now()}; _save(d)
            return {"ok": True, "state": "sorted", "id": m["id"], "summary": "%s marked as not an ask: %s" % (m["id"], _short(why, 100))}
        if ask in ("close", "note"):
            a = find(id)
            if not a:
                return {"ok": False, "state": "refused", "summary": "Refused: there is no ask %r." % id}
            if ask == "note":
                a["left"] = (left or "").strip(); a["noted"] = _now(); _save(d)
                return {"ok": True, "state": "noted", "id": a["id"], "summary": "%s still open; left: %s" % (a["id"], _short(left, 120))}
            if a.get("closed"):
                return {"ok": True, "state": "already_closed", "id": a["id"], "summary": "%s was closed on %s." % (a["id"], a["closed"][:10])}
            if not _evidence_ok(evidence):
                return {"ok": False, "state": "refused", "id": a["id"],
                        "summary": "Refused: %r is not evidence. Give something a person can open: a link, a file path, or a count from a run. Ask %s stays open." % (_short(evidence, 60), a["id"])}
            a["closed"] = _now(); a["evidence"] = evidence.strip(); _save(d)
            return {"ok": True, "state": "closed", "id": a["id"], "summary": "%s closed with evidence: %s" % (a["id"], _short(evidence, 120))}
        if ask == "told":
            if len((words or "").split()) < 4:
                return {"ok": False, "state": "refused", "summary": "Refused: say what was done this turn in a full sentence."}
            unsorted, opened = _state(d)
            d["turns"].append({"at": _now(), "did": words.strip(), "unsorted_then": len(unsorted), "open_then": len(opened)})
            d["turns"] = d["turns"][-400:]; _save(d)
            return {"ok": True, "state": "told", "unsorted_count": len(unsorted), "open_count": len(opened),
                    "summary": "Kept. %d message(s) still not sorted, %d ask(s) still open." % (len(unsorted), len(opened))}
        if ask == "weakness":
            if len((words or "").split()) < 2 or len((remedy or "").split()) < 3:
                return {"ok": False, "state": "refused", "summary": "Refused: a weakness needs a name (words) and what now stops it (remedy)."}
            d["weaknesses"].append({"name": words.strip(), "remedy": remedy.strip(), "at": _now()}); _save(d)
            return {"ok": True, "state": "kept", "summary": "Weakness kept: %s. Remedy: %s" % (_short(words, 80), _short(remedy, 120))}
        if ask == "decided":
            if len((words or "").split()) < 3 or len((why or "").split()) < 3:
                return {"ok": False, "state": "refused", "summary": "Refused: say the decision (words) and the reason (why), three words or more each."}
            d["decisions"].append({"n": len(d["decisions"]) + 1, "at": _now(), "decided": words.strip()[:600], "why": why.strip()[:600]}); _save(d)
            return {"ok": True, "state": "kept", "decisions": len(d["decisions"]), "summary": "Decision %d kept with its reason." % len(d["decisions"])}
        if ask == "resume":
            unsorted, opened = _state(d); owed = [h for h in d["hand"] if not h.get("became")]
            return {"ok": True, "state": "resume", "read_this_first": "Your earlier thinking is not available. Do not re-read the whole chat to rebuild it. Carry on from this record: it was written as the work happened.",
                    "last_told": [{"at": t["at"], "did": _short(t.get("did"), 300)} for t in d["turns"][-limit:]],
                    "decisions": [{"at": x["at"], "decided": _short(x["decided"], 240), "why": _short(x["why"], 240)} for x in d["decisions"][-limit:]],
                    "unsorted_messages": unsorted[:limit], "unsorted_count": len(unsorted), "open_asks": opened[:limit], "open_count": len(opened),
                    "hand_steps_owed": [{"id": h["id"], "did": _short(h["did"]), "wanted": _short(h["wanted"])} for h in owed[:limit]], "weaknesses": [w["name"] for w in d["weaknesses"]],
                    "summary": "Resume from the record: %d thing(s) told, %d decision(s), %d message(s) not sorted, %d ask(s) open, %d hand step(s) owed." % (
                        len(d["turns"]), len(d["decisions"]), len(unsorted), len(opened), len(owed))}
        if ask == "by_hand":
            if len((words or "").split()) < 3 or len((wanted or "").split()) < 3:
                return {"ok": False, "state": "refused", "summary": "Refused: say what was done by hand (words) and the agent action it should become (wanted)."}
            h = {"id": "h%d" % (len(d["hand"]) + 1), "at": _now(), "did": words.strip(), "wanted": wanted.strip()}
            d["hand"].append(h); _save(d)
            return {"ok": True, "state": "kept", "id": h["id"], "owed": sum(1 for x in d["hand"] if not x.get("became")),
                    "summary": "Hand step %s kept. %d hand step(s) are owed an agent action." % (h["id"], sum(1 for x in d["hand"] if not x.get("became")))}
        if ask == "owed":
            owed = [h for h in d["hand"] if not h.get("became")]
            return {"ok": True, "state": "owed", "owed_count": len(owed), "became_count": len(d["hand"]) - len(owed),
                    "owed": [{"id": h["id"], "at": h["at"], "did": _short(h["did"]), "wanted": _short(h["wanted"])} for h in owed[:limit]],
                    "summary": "%d hand step(s) owed an agent action, %d already became one." % (len(owed), len(d["hand"]) - len(owed))}
        if ask == "became":
            h = next((x for x in d["hand"] if x["id"] == (id or "").strip().lower()), None)
            if not h:
                return {"ok": False, "state": "refused", "summary": "Refused: there is no hand step %r." % id}
            if not _evidence_ok(evidence):
                return {"ok": False, "state": "refused", "summary": "Refused: %r is not evidence that %s became an agent action. Name the agent file and its test count." % (_short(evidence, 60), h["id"])}
            h["became"] = evidence.strip(); h["became_at"] = _now(); _save(d)
            return {"ok": True, "state": "became", "id": h["id"], "summary": "%s is now an agent action: %s" % (h["id"], _short(evidence, 120))}
        if ask == "hand_over":
            unsorted, opened = _state(d)
            rec = {"kind": "keeper hand over", "at": _now(), "unsorted_messages": unsorted, "open_asks": opened,
                   "hand_steps_owed": [h for h in d["hand"] if not h.get("became")], "weaknesses": d["weaknesses"], "last_turns": d["turns"][-10:]}
            p = _home() / ("hand-over-%s.json" % _now().replace(":", "")[:17]); _home().mkdir(parents=True, exist_ok=True)
            p.write_text(json.dumps(rec, indent=1, ensure_ascii=False))
            return {"ok": True, "state": "handed_over", "file": str(p), "open_count": len(opened), "unsorted_count": len(unsorted),
                    "summary": "Hand over written to %s: %d open ask(s), %d unsorted message(s), %d hand step(s) owed." % (p, len(opened), len(unsorted), len(rec["hand_steps_owed"]))}
        if ask == "absorb":
            src = Path(os.path.expanduser((source or "").strip()))
            if not source or not src.exists():
                return {"ok": False, "state": "refused", "summary": "Refused: %r is not a record folder or a hand over file on this computer." % source}
            if src.is_dir():
                keep_home = os.environ.get("KEEPER_HOME"); os.environ["KEEPER_HOME"] = str(src)
                try:
                    od = _load(); ou, oo = _state(od)
                finally:
                    if keep_home is None: os.environ.pop("KEEPER_HOME", None)
                    else: os.environ["KEEPER_HOME"] = keep_home
                rec = {"unsorted_messages": ou, "open_asks": oo, "hand_steps_owed": [h for h in od["hand"] if not h.get("became")], "weaknesses": od["weaknesses"]}
            else:
                rec = json.loads(src.read_text())
            if os.path.realpath(str(src)) == os.path.realpath(str(_home())):
                return {"ok": False, "state": "refused", "summary": "Refused: that is this Keeper's own record."}
            have = {(a.get("from"), a.get("from_id")) for a in d["asks"]}; n = 0; tag = str(src)
            for a in rec.get("open_asks", []):
                if (tag, a.get("id")) in have: continue
                d["asks"].append({"id": "a%d" % (len(d["asks"]) + 1), "since": a.get("since") or _now(), "words": a.get("words", ""), "left": a.get("left", ""),
                                  "from": tag, "from_id": a.get("id"), "added": _now()}); n += 1
            for m in rec.get("unsorted_messages", []):
                if (tag, m.get("id")) in have: continue
                d["asks"].append({"id": "a%d" % (len(d["asks"]) + 1), "since": m.get("at") or _now(), "words": m.get("words", ""),
                                  "left": "came over unsorted: decide whether it is an ask", "from": tag, "from_id": m.get("id"), "added": _now()}); n += 1
            hn = 0; hh = {(h.get("from"), h.get("from_id")) for h in d["hand"]}
            for h in rec.get("hand_steps_owed", []):
                if (tag, h.get("id")) in hh: continue
                d["hand"].append({"id": "h%d" % (len(d["hand"]) + 1), "at": h.get("at") or _now(), "did": h.get("did", ""), "wanted": h.get("wanted", ""), "from": tag, "from_id": h.get("id")}); hn += 1
            names = {w["name"] for w in d["weaknesses"]}
            for w in rec.get("weaknesses", []):
                if w.get("name") not in names: d["weaknesses"].append(dict(w, **{"from": tag}))
            d["absorbed"].append({"at": _now(), "source": tag, "asks": n, "hand_steps": hn}); _save(d)
            return {"ok": True, "state": "absorbed", "asks_taken": n, "hand_steps_taken": hn, "source": tag,
                    "summary": "Took over %d open ask(s) and %d owed hand step(s) from %s. Asking twice takes nothing twice." % (n, hn, tag)}
        return {"ok": False, "state": "refused", "summary": "Keeper does not know %r. Use open, left, resume, add, not_an_ask, close, note, told, decided, weakness, by_hand, owed, became, hand_over or absorb." % ask}


def _self_test():
    tmp = tempfile.mkdtemp(prefix="keeper-test-"); os.environ["KEEPER_HOME"] = tmp
    with open(os.path.join(tmp, "inbox.jsonl"), "w") as f:
        f.write(json.dumps({"at": "2026-01-02T09:00:00", "words": "Build me a way to send a big file from my phone"}) + "\n")
        f.write(json.dumps({"at": "2026-01-03T09:00:00", "words": "thanks"}) + "\n")
    k = KeeperAgent(); go = lambda **kw: json.loads(k.perform(**kw)); out = []
    t = lambda name, ok: out.append((name, bool(ok)))
    r = go(ask="open"); t("an unsorted message counts as open", r["unsorted_count"] == 2 and r["open_count"] == 0)
    r = go(ask="add", words="Send a big file from my phone", from_message="m1"); t("add keeps the ask with the message's date", r["ok"] and r["id"] == "a1")
    t("the ask is open since the day it was said", go(ask="open")["open_asks"][0]["since"].startswith("2026-01-02"))
    t("not an ask needs a reason", not go(ask="not_an_ask", id="m2", why="")["ok"])
    t("not an ask with a reason sorts it", go(ask="not_an_ask", id="m2", why="a thank you only")["ok"] and go(ask="open")["unsorted_count"] == 0)
    for bad in ("done", "", "it works", "fixed it all now ok"):
        t("close refuses %r" % bad, not go(ask="close", id="a1", evidence=bad)["ok"])
    t("still open after refusals", go(ask="open")["open_count"] == 1)
    t("note keeps what is left", go(ask="note", id="a1", left="the phone page is not built")["ok"] and go(ask="open")["open_asks"][0]["left"].startswith("the phone"))
    t("close with evidence closes", go(ask="close", id="a1", evidence="https://example.com/proof, 3 of 3 files arrived")["state"] == "closed")
    r = go(ask="open"); t("closed asks are kept, not deleted", r["open_count"] == 0 and r["closed_count"] == 1)
    t("told needs a sentence", not go(ask="told", words="stuff")["ok"])
    t("told is kept and shown next turn", go(ask="told", words="Built the phone page and proved three files")["ok"] and go(ask="open")["last_turn"]["did"].startswith("Built"))
    t("an ask needs words", not go(ask="add", words="x")["ok"])
    t("a weakness needs a remedy", not go(ask="weakness", words="forgets old asks", remedy="")["ok"])
    t("a weakness is kept and listed", go(ask="weakness", words="forgets old asks", remedy="a hook asks the Keeper every turn")["ok"] and go(ask="open")["weaknesses"] == ["forgets old asks"])
    t("left reads for the person", go(ask="left")["state"] == "left")
    t("an unknown ask is refused", not go(ask="erase")["ok"])
    t("a decision needs its reason", not go(ask="decided", words="use the staging catalog", why="")["ok"])
    t("a decision is kept with its reason", go(ask="decided", words="use the staging catalog first", why="a new thing starts as staging")["decisions"] == 1)
    before = json.dumps(_load(), sort_keys=True); rs = go(ask="resume")
    t("resume gives told, decisions and open asks", rs["ok"] and rs["decisions"][0]["why"] == "a new thing starts as staging" and "last_told" in rs and "open_asks" in rs and "not available" in rs["read_this_first"])
    t("resume changes nothing", json.dumps(_load(), sort_keys=True) == before)
    t("a hand step needs the action it should become", not go(ask="by_hand", words="ran the judge myself", wanted="")["ok"])
    t("a hand step is kept and owed", go(ask="by_hand", words="ran the judge myself", wanted="a judge action on the owner agent")["owed"] == 1 and go(ask="open")["hand_steps_owed"] == 1)
    t("became needs evidence", not go(ask="became", id="h1", evidence="done")["ok"] and go(ask="owed")["owed_count"] == 1)
    t("became with evidence pays it", go(ask="became", id="h1", evidence="owner_agent.py judge action, self-test 12 of 12")["ok"] and go(ask="owed")["owed_count"] == 0)
    go(ask="add", words="Rename the page to Punch List"); go(ask="by_hand", words="edited the page by hand", wanted="a page action")
    ho = go(ask="hand_over"); t("hand over writes one file with the open state", ho["ok"] and os.path.exists(ho["file"]) and ho["open_count"] == 1)
    first = tmp; second = tempfile.mkdtemp(prefix="keeper-test-b-"); os.environ["KEEPER_HOME"] = second
    r = go(ask="absorb", source=first); t("a new chat absorbs another Keeper's folder", r["ok"] and r["asks_taken"] == 1 and r["hand_steps_taken"] == 1)
    o = go(ask="open"); t("absorbed asks keep their first date and are open here", o["open_count"] == 1 and o["hand_steps_owed"] == 1 and o["weaknesses"] == ["forgets old asks"])
    t("absorbing twice takes nothing twice", go(ask="absorb", source=first)["asks_taken"] == 0)
    t("absorb also reads a hand over file", go(ask="absorb", source=ho["file"])["ok"])
    t("absorb refuses its own record", not go(ask="absorb", source=second)["ok"])
    t("absorb refuses a path that is not there", not go(ask="absorb", source="/no/such/place")["ok"])
    for name, ok in out:
        print(("PASS " if ok else "FAIL ") + name)
    n = sum(1 for _, ok in out if ok); print("%d of %d passed" % (n, len(out)))
    return n == len(out)


def _main():
    if sys.argv[1:] == ["--self-test"]:
        sys.exit(0 if _self_test() else 1)


if __name__ == "__main__":
    _main()
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
