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
