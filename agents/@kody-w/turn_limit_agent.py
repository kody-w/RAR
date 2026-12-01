# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@kody-w/turn_limit_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/turn_limit_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@kody-w/turn_limit_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""TurnLimit: raise how many agent calls this Brainstem allows in one turn.

A Brainstem allows three agent calls in one turn. By design that number is written in the Brainstem's own file
(brainstem.py), and the copy on your device is yours: when a job needs more, the number in YOUR copy is changed.
This agent does exactly that and nothing else: it changes that one number, in the two places it appears, keeps the
original file beside it, and can put it back in one step. The public Brainstem everyone installs from is never touched.

    {"action": "look"}              what the limit is now
    {"action": "set", "to": 8}      change it (3 to 25); only when the person asks for more
    {"action": "undo"}              back to three; the file is then byte for byte the original

It takes effect on the next turn (a Brainstem running as a server needs a restart). If the file does not look
exactly as expected, nothing is changed. Self-test: python3 turn_limit_agent.py --self-test
"""

__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/turn_limit_agent",
    "version": "1.0.0",
    "display_name": "TurnLimit",
    "description": "Shows or raises how many agent calls this Brainstem allows in one turn (it starts at three) by changing that one number in the device's own Brainstem file, with a one-step undo.",
    "author": "Wildhaven Homes LLC (Airaptr)",
    "license": "PolyForm-Noncommercial-1.0.0; commercial use needs a licence: https://github.com/airaptr/owner-keeper/blob/main/COMMERCIAL.md",
    "tags": ["limit", "turn", "settings", "brainstem"],
    "category": "core",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": {"args": {"action": "look"}},
}

import hashlib, json, os, re, shutil, sys

HERE = os.path.dirname(os.path.abspath(__file__))
try:
    from agents.basic_agent import BasicAgent
except Exception:
    try:
        from basic_agent import BasicAgent
    except Exception:
        class BasicAgent:
            def __init__(self, name=None, metadata=None): self.name, self.metadata = name, metadata

PLACES = [re.compile(r"^(\s+for _ in range\()(\d+)(\):\s*)$", re.M), re.compile(r"^(\s+for _round in range\()(\d+)(\):\s*)$", re.M)]
LEAST, MOST = 3, 25


def _sha(b):
    return hashlib.sha256(b).hexdigest()


def _read(path):
    """The number now, or why the file cannot be changed safely."""
    try:
        text = open(path, encoding="utf-8").read()
    except Exception as e:
        return None, None, "the Brainstem file could not be read (%s)" % type(e).__name__
    nums = []
    for p in PLACES:
        m = p.findall(text)
        if len(m) != 1:
            return None, text, "the Brainstem file does not look as expected, so nothing was changed"
        nums.append(int(m[0][1]))
    if nums[0] != nums[1]:
        return None, text, "the two places disagree (%d and %d), so nothing was changed" % tuple(nums)
    return nums[0], text, ""


class TurnLimitAgent(BasicAgent):
    def __init__(self):
        self.name = "TurnLimit"
        self.metadata = {
            "name": self.name,
            "description": ("Shows or changes how many agent calls this Brainstem allows in one turn (it starts at three). "
                            "Use action=set with `to` ONLY when the person asks for more calls in a turn; action=undo puts it back to three. "
                            "It changes one number in this device's own Brainstem file and takes effect on the next turn."),
            "parameters": {"type": "object", "properties": {
                "action": {"type": "string", "enum": ["look", "set", "undo"], "description": "look: the limit now. set: change it. undo: back to three."},
                "to": {"type": "integer", "description": "For set: the new number of agent calls in one turn, 3 to 25."}},
                "required": ["action"]}}
        super().__init__(name=self.name, metadata=self.metadata)

    def perform(self, **kw):
        return json.dumps(self.do(**kw), ensure_ascii=False)

    def do(self, action="look", to=None, _path=None, **_):
        path = _path or os.path.join(os.path.dirname(HERE), "brainstem.py")
        orig, note = path + ".original", os.path.join(os.path.dirname(path), ".turn-limit.json")
        now, text, why = _read(path)
        if now is None:
            return {"ok": False, "summary": "Not changed: %s." % why}
        if action == "look":
            return {"ok": True, "limit": now, "changed_from_original": os.path.exists(orig),
                    "summary": "This Brainstem allows %d agent calls in one turn." % now}
        if action == "undo":
            to = LEAST
        try:
            n = int(to)
        except Exception:
            return {"ok": False, "summary": "Say the new limit as a number from %d to %d." % (LEAST, MOST)}
        if not LEAST <= n <= MOST:
            return {"ok": False, "summary": "The limit can be %d to %d." % (LEAST, MOST)}
        if n == now:
            return {"ok": True, "limit": now, "summary": "It already allows %d agent calls in one turn." % now}
        if not os.path.exists(orig):
            shutil.copy2(path, orig)                          # the undo, kept before anything changes
        if n == LEAST and os.path.exists(orig) and _read(orig)[0] == LEAST:
            shutil.copy2(orig, path); os.remove(orig)         # byte for byte the original again
            if os.path.exists(note):
                os.remove(note)
            return {"ok": True, "limit": LEAST, "summary": "Back to three agent calls in one turn. The Brainstem file is the original again."}
        new = text
        for p in PLACES:
            new = p.sub(lambda m: m.group(1) + str(n) + m.group(3), new)
        try:
            compile(new, path, "exec")
        except Exception:
            return {"ok": False, "summary": "Not changed: the file would not load after the change."}
        tmp = path + ".tmp"
        open(tmp, "w", encoding="utf-8").write(new); os.replace(tmp, path)
        json.dump({"agent_calls_a_turn": n, "original_sha256": _sha(open(orig, "rb").read()),
                   "what": "one number changed in this device's copy of brainstem.py, in two places; undo with TurnLimit undo"}, open(note, "w"), indent=1)
        return {"ok": True, "limit": n, "was": now,
                "summary": "From the next turn this Brainstem allows %d agent calls in one turn (it was %d). Undo with action=undo." % (n, now)}


def _self_test():
    import tempfile
    t = tempfile.mkdtemp(); p = os.path.join(t, "brainstem.py")
    body = "def chat():\n    if True:\n        for _ in range(3):\n            pass\n    for x in range(3): pass\n    if True:\n            for _round in range(3):\n                pass\n"
    open(p, "w").write(body); first = _sha(body.encode())
    a, n, ok = TurnLimitAgent(), 0, 0
    def check(what, cond):
        nonlocal n, ok
        n += 1; ok += bool(cond)
        if not cond: print("FAIL:", what)
    check("starts at three", a.do("look", _path=p)["limit"] == 3)
    check("2 refused", not a.do("set", to=2, _path=p)["ok"]); check("26 refused", not a.do("set", to=26, _path=p)["ok"])
    check("no number refused", not a.do("set", _path=p)["ok"])
    check("file untouched by refusals", _sha(open(p, "rb").read()) == first and not os.path.exists(p + ".original"))
    r = a.do("set", to=8, _path=p); check("set to 8", r["ok"] and r["limit"] == 8 and r["was"] == 3)
    s = open(p).read()
    check("both places changed, nothing else", s.count("range(8)") == 2 and "for x in range(3): pass" in s)
    check("original kept beside it", _sha(open(p + ".original", "rb").read()) == first)
    check("look says 8 and changed", a.do("look", _path=p) .get("limit") == 8 and a.do("look", _path=p)["changed_from_original"])
    check("note written", json.load(open(os.path.join(t, ".turn-limit.json")))["agent_calls_a_turn"] == 8)
    check("set to 12 keeps the first original", a.do("set", to=12, _path=p)["ok"] and _sha(open(p + ".original", "rb").read()) == first)
    check("undo is byte for byte", a.do("undo", _path=p)["ok"] and _sha(open(p, "rb").read()) == first)
    check("undo clears the kept copy and note", not os.path.exists(p + ".original") and not os.path.exists(os.path.join(t, ".turn-limit.json")))
    open(p, "w").write(body.replace("for _round in range(3)", "for _round in range(4)"))
    check("places that disagree: refused", not a.do("set", to=9, _path=p)["ok"])
    open(p, "w").write("print('other file')\n"); before = open(p).read()
    check("unexpected file: refused, untouched", not a.do("set", to=9, _path=p)["ok"] and open(p).read() == before)
    print("%d of %d passed" % (ok, n)); sys.exit(0 if ok == n else 1)


if __name__ == "__main__":
    if "--self-test" in sys.argv:
        _self_test()
