---
name: "rar-kody-w-turn-limit"
description: "Shows or changes how many agent calls this Brainstem allows in one turn (it starts at three). Use action=set with `to` ONLY when the person asks for more calls in a turn; action=undo puts it back to three. It changes one number in this device's own Brainstem file and takes effect on the next turn."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/turn_limit_agent", "rar_sha256": "6e063eddc8ff3330e2c172b5a3caad1be9c0d9d6dd1bbb6f90b8cfa5c737d49f", "source_kind": "rar-agent", "source_commit": "ff42d4d7711d2815ab41eb44ab8a8968448a244a", "author": "Wildhaven Homes LLC (Airaptr)", "tags": ["limit", "turn", "settings", "brainstem"]}
---

TurnLimit: raise how many agent calls this Brainstem allows in one turn.

A Brainstem allows three agent calls in one turn. By design that number is written in the Brainstem's own file
(brainstem.py), and the copy on your device is yours: when a job needs more, the number in YOUR copy is changed.
This agent does exactly that and nothing else: it changes that one number, in the two places it appears, keeps the
original file beside it, and can put it back in one step. The public Brainstem everyone installs from is never touched.

    {"action": "look"}              what the limit is now
    {"action": "set", "to": 8}      change it (3 to 25); only when the person asks for more
    {"action": "undo"}              back to three; the file is then byte for byte the original

It takes effect on the next turn (a Brainstem running as a server needs a restart). If the file does not look
exactly as expected, nothing is changed. Self-test: python3 turn_limit_agent.py --self-test

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "action": {
      "description": "look: the limit now. set: change it. undo: back to three.",
      "enum": [
        "look",
        "set",
        "undo"
      ],
      "type": "string"
    },
    "to": {
      "description": "For set: the new number of agent calls in one turn, 3 to 25.",
      "type": "integer"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `turn_limit_agent.py` and embedded as the fenced Python below (sha256 6e063eddc8ff3330…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `turn_limit_agent.py` first:

```bash
python3 turn_limit_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 turn_limit_agent.py   # or on stdin
python3 turn_limit_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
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
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
