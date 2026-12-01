---
name: "rar-kody-w-keeper"
description: "Keeps the list of everything the person asked for, so nothing is forgotten. Use it whenever someone asks what is open, what is left, what was asked, what was done, or wants to add, close or sort an ask. It is the only source for those answers: never answer them from memory. ask='open': what is not sorted and what is open, oldest first (the AI asks this at the start of every turn). ask='left': the same list in plain words for the person. ask='add': keep a new ask (needs words; from_message when it came from an unsorted message). ask='not_an_ask': mark an unsorted message as not an ask (needs id and why). ask='close': close an ask (needs id and evidence a person can open: a link, a file path, a count from a run; 'done' is refused). ask='note': say what is still left on an open ask (needs id and left). ask='told': the AI says what it did this turn (needs words). ask='weakness': keep a named AI weakness and its remedy (needs words and remedy). ask='by_hand': keep a step the AI did by hand (needs words, and wanted: the agent action it should become). ask='owed': hand steps that are not an agent action yet. ask='became': a hand step is now an agent action (needs id like h2 and evidence). ask='hand_over': the whole open state as one record, for another chat to take over. ask='absorb': take in another Keeper's record (needs source: the path of its record folder or of a hand_over file). ask='decided': keep one decision and its reason in plain words (needs words, and why), so the reasoning outlives the AI's own memory of it. ask='resume': everything an AI needs to carry on with no memory of its earlier thinking (after a sign-in change, a new chat or a summary): the last things told, the decisions and why, open asks, owed hand steps. Changes nothing. It deletes nothing and sends nothing anywhere."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/keeper_agent", "rar_sha256": "06e45d3960d8e9852331efcb9a0358a1069ef18933f881f8157598b5addf8bab", "source_kind": "rar-agent", "source_commit": "22f3608dbb8587c74aa14a82951553ff83fb11df", "version": "1.0.1", "author": "Wildhaven Homes LLC (Airaptr)", "tags": ["keeper", "asks", "memory", "handover", "owner"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/keeper_agent`. The original RAPP
agent is preserved byte-for-byte in `keeper_agent.py` and in the RCI capsule.

When Scout can execute local files, resolve this skill directory and run:

```bash
python3 scripts/run_agent.py --preflight
echo '{}' | python3 scripts/run_agent.py
```

Pass the real JSON arguments instead of `{}`. The runner verifies the linked
agent SHA-256 before importing it. If preflight reports a host dependency that
Scout cannot satisfy, use the `brainstem_chat` MCP tool to run the canonical
agent in the user's Brainstem. Never paraphrase the factory or agent into a new
implementation. The generic direct-file commands in the generated Toaster
section are recovery guidance; Scout should prefer the verified runner.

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
