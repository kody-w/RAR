---
name: "rar-kody-w-turn-limit"
description: "Shows or changes how many agent calls this Brainstem allows in one turn (it starts at three). Use action=set with `to` ONLY when the person asks for more calls in a turn; action=undo puts it back to three. It changes one number in this device's own Brainstem file and takes effect on the next turn."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/turn_limit_agent", "rar_sha256": "6e063eddc8ff3330e2c172b5a3caad1be9c0d9d6dd1bbb6f90b8cfa5c737d49f", "source_kind": "rar-agent", "source_commit": "ff42d4d7711d2815ab41eb44ab8a8968448a244a", "author": "Wildhaven Homes LLC (Airaptr)", "tags": ["limit", "turn", "settings", "brainstem"]}
---

## Microsoft Scout runtime

This is the reversible Scout projection of `@kody-w/turn_limit_agent`. The original RAPP
agent is preserved byte-for-byte in `turn_limit_agent.py` and in the RCI capsule.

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

<!-- rci-capsule:v1:H4sIAAAAAAAC/61ZWbOjyJX+K4rrB3cPVcUqQOVwxGhDbJJYBAhNTXSxJPsmVkFP//dJpFvXbbvth4nRgwLQybN+5ztJ6tc3p2ujsn77+mbFmR85PSgWfJmDZiHL28VP67h2qrb++e3Tmw8ar46rNi4LKK1H5dAsynrhRU4RQnF4v8idYlw4ISjahedkWbNoo7hZbGonLpoW5Av4bF4VF4uyAIu2q4vFT3G7aFqnbpuF00L5GoCfvyyMBiwcbzb11wa0iyFuo8X3tvy+OJ9kezFE0Mk2AosK1E1ZLJwmbRYB9CUva/BuGdpwnhb+8kNRV/jlouqgIWjSdbx00ZYvg18WQvsRx+xZ0eUuqGcdzwB80Mce+DP8bSh+F00QZ9DLwl+0TgoXgiAAXgvXP10rwKN92v8CUwceTl5loHn7+l///ekthtdvX3998zKngY/eLlBKjvO4Xc+Zg+IZ9AQ+r0ZYmQLewzBhdDl85INg8X73UwOy4NPiP/4jHX7++q1YvH9q8ExrAvPyxe/yqnnKffHLn56SnxagaLoa/OI0Xhz/lXOyBvz89ht0CsZUd89MzT796U+LY+zVZVMG7UL3yq5d1F3Rxjn4VnwrLnNW4uYZaA16WIXYhbl4yVV1mYCnokUZLL7/Z1r64+cBnd36JZvD/OWJkO9fFhe4vKzjMC6cbKGtFeVb8QIPVF3VoAF1D/yFO7bgM4z483wx1+T7P6r6Uo3fn4WIX7nXtgJEQdV0Gfgyu2vNeHk55znFAjyA10FVWQmh8qxi8wmG0ZRZD14Fb9I4yxZ+XMM4ynp86obhf52Vff/+3XWa6FvxKg+5eHVFg0KBD3cWnz/DAIIsDqP2WwG8qFz8+dff/rz4n8W/W/VUPttQIDDekws9FPXzaeHUYZdDsRnZEH2O/0zur7+9pxGqKSBiYSniIAavxVlcpMD/kVOdX38mlvTCBcHcJRCEZd3GRQi7AeI/WHz4C43OP8F+hD3dtBD9FSh8UHgj1OrAcD4yWZSwd502boLx06JrwNPqd/dHg/wCW6r9vjhuFdhpZTa3G3TzKQQXl0UM0/9R8ddzqKT+8+8Y48viNMNrUTmQhqLaebcROK+6wJb/sRwqd2DTDd+Kub3AnCpnxuArPVAIZsZ7L+nnZ+d6ZQ75ym9+2H7KOC1E3KV0oPH6W9G849ip51J4JXRlXIRd7DuFB/7yDqkmKrvMf+YPejpreq+C/16VJwY/mvzrAgYH4/i/8eVT1/qfRZ489neqfr9osRlhGZs4LJ4l/OC3ZjHUcdvC7njPwYfed7KbE/Wt+OmjpBCkkEKenDdXsYRIh+kZy65+J8lZ53zbfH2xtLNIShfWBcA8z+z86UWOH/xqnw3tpQcufFGw/+WdYF7R+OXMrQ9Y8ewFwKd5CL1oBi+A/PV1JvQf9P2U+BuHf/oRWTtA8s8cDzzp36kq4NSw7VMAqme3fCs+mOiJDhemy4fhtK9wZ96As+NjdLxnF+akeiGs6twMAuxvhZlxO84y8/2zIkFd5nOYxRPSbdl50TPYF3n/+u3tNai+vX1dfHvLyjL99vbb4u8+Q/SckXNrQyQ9dZXDHy6HU/Pb2yd40ZbzA/Zd0StLcxQ/kXM/Esuf/wIDgZn9tzP1D03M8/SfPPy7ufqXV7PO6XwNi+JJ5k+1z4v2dwNgzgMcw/92li5+cn6X4bm7Zgw4M1U9h0X9jjRnpvN5U/Hzk9o+vHhiaWatZ3aLH6hyZoBV0CDwP30g63d4XOhwhH5uocqvH/z9BzMIkn7zQ3Ce4rAdIIO8fS26LPv0Vjg5+P2wn+c6ZLUcQKZp5u0AnJsw920MnnevTM9Xf7/vmj3/+jsMQAB8gcFDzz5q+2Uxl+brP+xx5m0I7Am4BXnqgLdwFfyeZd/grqQdq9k/uAuA0c87grb8Z+scrNzT2Kssw49OhrPoX3DPp8U70GYH3m1AtgYhqN9+g1ZqcO8gKfuzX+8x/82Z0p13ErMzsHXb1x7o1zeYMsd3Wuc9ae+bDSheO/XnZuZkFP+CQXPw/lUc+Nu/2oa8izWRA4cjlKMBRpPA9z02CEiSxADh4QzhLh3Scxwfd8HKw/yVT/vw2nXpYIW5rBc4S48hGZ9aBXNeIf954Jd5vsSz6SCgCJ/yGQbHfYLFl45L4cClKMdlHXZFsxTFOgS8/dvSNC7893heTs6Z+tgRPeHxCuvXN5emoCRPNcL69dmiiHmjCcYdN1dkooF9DPGtmAjmeUX6psSovi2lB3a7FJRb3BiRx6ShZ9mPpcVSQ1xtaXqvYNugSVGPul0L81GcSeRO8PY+D3LyuCKnqAD7AF2uGHSQVjTo+TS57EbUuN+WN9F5cGVDGaqMVj4WybiZi7GsZFzYeuPo95sdLaWUvrcCdnUkHVk5H5PBwEsdRc5FsI8p017iRrXNzDsvBrSeXjFNjDxRzo/a4XFQ81tNdUE2XZbBdDAIob3lll5mLXfginLn2foWZDv5zG7XJhmKtbDc3kZCTY0kQ4OLjSSucscYnpI8Og4ko6DuYDImNpRu7oETlUe+83qPwHJyIlmm2LLmTnjoDz7Ty6Y5LTf7GtfEQomKa2WJZy4pG/yI1BgfSiVqbeg+PCau7ETuHnFjQ7ty632TpgawKDS6lFUQ8/k+X20kIlGVUc0HRfcHlSizi22wsmcVSyO4+mkjVLd7yvBgVdGbqB9FpZJGH+Z5Q7oYovQMkG3zYFhisXfy5eYa5kK7K+THRO4HB4/P/iUrKk/uDAPPHkRaT1OWTq1aCMhNdgz93h5tGjE3xiG/39anBmyAyKOlUEq4ThDjPgm1iGLRurkK4w0/eNfNsRymspa6jRJtUj68RsiUGJUpHjrJ3uvilmos4DimvhzB2I1gb1lmfM1BlUhyq2xTS8pvHEDTKFhdWdezs27Fi2lyP7frLau68YVZhoSMEbxx3lujK6AI6Cmm7s72g9ATx93u1Zsso0cTi6L1mnf38uEinu65VgUDEJzUjbYis6GoqSmITdg4gSGvBEQWrVSTHssg9Y/azrwbk2kKae3V9kFQcwpifYuezceF4R3muMUAe/FTiwU3Ksm0Dc9zZw2JEuVgMpVEbMpW1W7ShUmPiC6q6TYHalGW5fGEYBOLKjXfLu3zLhaNBmvMjUctCW93H5JtpjT5UgX6xBxVv5OtY4N10b4kwsTAV+ap8Sv5lh2tGjveW48Tcs8eWkJYnU1ZMYXrttgrOT6wiYQku/PN4nRnMB3tXu5p6v44nFpZy2+P4OQ42bRO7a1Q3bPmMhVZYGi41TkGckrU7XRMV+Joj5axvt+Rm2j4aiQrda/KLDXpvZdONOo5E09ZN86q1k7Bc4po4k3RXuROl8Mc5pA/qWbNPWQPYBd8iYQu+ojHYek2/B0GoGdbUpT9dm8xak7eMqE6DSA+YfJxjZuarbJa4dBnWyiQcOm5QtIft0gT1l6HxyVw02PU2BspNBpbA8XF2jiPfGnhcrtJYn1j4cfRcQZCqK9ju7FOk1RgrK5U3Po+7FcPwxUe+LphITfrD3u/edhp2Skhuk96+UFx3SkT4zNG2UKJJhuX5stbLE3EgJqswt31y+R5B0znU1vhNd5PiMvdkc3ASRxGONNdb+8uRVCUeJhUrR+ptMflvLPD+uMowz1AEWOiBNZqFKGrA8rxQAjzNimOLj2RQZDYVrVvuuqwv6hLJ5LiTQVOazS6i5xennohu2yWmhWGQucouspdH1oalujDyDFtDbTSbdeTZhUVhnD+Q971dxfLEVzQDIvbB32wPBY0MOl8Q6Njsr0nUgcelzVjJ0cQA1bkuiGtlATtTe9M7w4yY3EVsJE4HENlu5u0dTPqQWIeyxPP0Eh3lW8EEvRJuNz5Upl6gaAPeETWueirNBgEBuPHrLZ33KnAO9XX0btHnir8YII6zbWzK41l4NfiTbHr/fFyX0ldZeUmZeRTaeqomex1Ab/cNEJkMc/eddVa6JqrtO3V1QbYtmw2bI2dO8K+G7rd7iNNNYh12UhcLrpOTPNJcU2ic6GZlNMYFzJj9SkNwvVlzxVrasiwUyCPjVZaiumcWUqZVhSiLuX0HMeppd4gDQtrwOLk2Vcwcmh3cTkMK57ks3MjxqwROkk3lVuA3+UULQ2vWK3VSsEBt/dQikd0fIm3W9k9uHd/S5A31b5uzpVvrZgWE9DUvAv7A+Y1SYFtt+z67G+mOI33milmt61+WkosQuRisz1Eq9uOJehpawR+yXriQFajrxRLPKJMopK2NpxwaU26K4ZBjV3Ydur+TqUa3/cI3DnQax5BRIVEagbVloG3dycM8ZGuJKzzQ+lHRO2L1akQiSATeklHfL0Eibm58Uc/KgJTB4kSHO4nY7fJcOuw2ab7IAiE3oRbAUS77O9tz7PLbKxuZ12DgJjwnYhPqnDni0C6IxYdkqlxC+VlbpUhf1Y4Nb7WIbdZjsjhcG86wyL5/PgQhejy2K5Txh/j4czXLTLsZer8IJWlc07Me5uTVoF25dG6R/ajfoidtY+kMqbZblWRDxOP8PI6ZhtkvztvolHUo1p3r9c2oir0oJIHbkUmnNI4nsBFyTIVWSABh3RQbiue1sPKM4KqE4eDqO5KUNjufc8vryf7VFyB2dCmu+8KghSijSreG1kWBnJXVIAF13pgemXbBuL2dOrWt63nBXA7QxCyWlzvq5W6Olyy1aUGhZe4DdNp/RLcvUTirN1RwJaIMoq1ZJaddJbOEwBEXIhngOM0ThyWme8jIom4j+tGqR+DgpNdhV6LsJDsiJY3YbcbmiW+vE7LvluRXkML3MBf+V2CdbtaxzgDVx8Ws0KPQdpTPRwUy1XPxDSzNqxxffROgl7T+CGp2/bUEU3Tx/05zoc9cR6QMsCU2nbALSdrbVAMkud4Yd9SD0PAaiE2Rtw7sauQL+43+yoa2/wku8egpfVe6iLS4lo9VXvetFWyhi3KrXjXUhTlEsZ+fW5LgriQRbiu1oOqIlFEIBRsluW9ybnLirxjsnZXdkvc1g8cHl9uST6SjtT03CHvTWL3CJhNu9NoCaiq3B3qm40TuPw41lexvlN9R48VJWqKKh/PfUcVvX2/4a2xIYv8TJCASsbtUSJlNiAZc2zRLTmW3pDHUoxh7tDF5Pl8Mrc4ZjqVShepd1mu5EmkVlgb5XffeZB8oiz5K7eDP+Ii2pPDikkO6cY+rl1JJNxLF+34PAC3qt2TNyVwH94jlUMfOZ2Fh3s8qdr6Emx3XrnJWfLEnx5yQYdFtM6SJPTWtcAn2OEqeK3DCVXRu7Vfs3tbQ07m/dJPEdzo2OZSLOWTvuNA5eRYDei6PxaZs5U7utyovDR2yEpvU8/ErAJEJ2ZPyWMf22Lfx+Z1XWv5Hl/rh/qa5vW1MCo8dBn/ICmrUlSuhDaRfixvrFLRvLHaHPeE410qtFLF8XI2+d0VD4wJBc4hsI+tyZ9OZJ3FAdrSEgG88Wq51OYGwDruvSXuOlIoUmB5qMXL1RmmFU1w68O2Q5F1c1dQIlJMtpqKXPYKtQgp5t42k1jvdpTJ+mIy+VKyH0riBFDM49LQJB8n7SJNabm52qWPW9idWVUBeqaHaIxyeu/U5X45qZZhFfYGvgjDPefBUOmBuodyv6dCyyWD0c9rN8fWWGwNWqzswry7mxJLodIBqYYl5bqCHxrxRQvXwp4Ut/qemNbegKNyMgUe2bb4UrmsUEcLZMUP6tuyb1mU2OSPnaDpq12qaxfzdMAsyiH94O6jnaxy3iQv+UoWhbiwQ6w76qxZxLySrgFqn6+YHeS0flyfPWaJIIf4oG4f43Q/5uVKcToGcbvwESoi4WQdLjwO6K46yuoE4pFwBPrRS9XeQpOOq/EhGHnBK2w5G30WH305OBGJtRm3571ykRqTIE+riWaYQ4ysVttop+T5Jl+vxRJj1KnnqDhXung87K53spCNZHmm75QvmnIPpOtNcRJp6U7OfXXFESG451BZ3Z75y9GxEIYhXbBXHMLP1VYTirXYy5W7vmRVCRBvgm8k/EnHiV1JcuqmwI/ZgWNgM7FNnIw8puiHWKdUhbnRK9vexahwO13Ces0/JsreItKksRmxSxqGEdY+2F6JzSDy/JZQ/Q2IrtptQDZGoHdlHRbHunPveAoMN0j2qU9Xww0wzNHJ2ahZuV6eua182Gqxy5IEwGtXZC4TRmwKlzy43r5lAaz25PCJ3SrctShsSUouYa9vkLKj8IPqAKLb3Qa+SAP5HprEWVrXo0RMt4MwaJcQfRCTu2Zpy7nCeUeOp70buTgGX66OJFM4RoYnrLW7X0JW7GrqeOynx/m8yyfrwjfCILoGwfTnC0d7F5+99Nr5cR5XiZ8ftg8NVoHsL1HbYx16tq0s72/lcOAE4rIrW8FW9y4xXeKgXR2vRB8nSsSrvbBb5pUSBB1ftnhbINQ49cfDFjW17nykQyu/4ufRouPcG8PDEc4b+P6hcuptvavR/m4SuXOSbWdSH/AV2hAjlSH54hq3Ooj09fE6wReqm1Xlt8slH1BEyQ8OdyTHM907nns9FmZ78JY27KodXWvepFHiEOcHCGFN5RID0R8MI281dtLI24mSE1Jf48t277DMHa056rQdc0yx3KRRaEU+5dWtvmpd1MHX4z1jxx2nqY+2PjPESIrsjUwm4Bo23KKQDEqvSheh1pKXkdop4R5gdLHBivjW1QEPnHxnu7sSoU/OA6cV59RuTtfIrJlb1Gtok1RXfalnahDc2M6hEd3qWojgCxK2x7GXB0/B+yOFm05AcbjYXYkajElDqlfU3bk5sx3uN28VSAU6HDZEdaKnS+qTzIkEU3pLLixLUBgxHioH41E+k9wqJUNyhwUnFSsN+FJ5orl9drFIvBhHzqoNGxjt0j0mWLnWOp+UbL6wcLXwd1pJoFsDa7RAvRYUJ8PtDJ63JzRRgPpYlnUR5jd30CNUtUTJkW9B04UHdkNL+FgIZhRo5/XNDchlm8WckUhsLyYm0TPkbTddcSzbCfZFHNbrt09v88Hn+9njH5xZzmdO/29HX69TqrKH9goPzCd6NXD8r09bX//I+H9/equ9GJp+ndc1WRe+H3u9Tus+z4s+Z+/Hpc34+lepLFrwaH+cq7ZO2DwPNd+l5iWvw835360GXn78ezHbe/5Z+TwthDah1d/+F251D3oCHwAA -->
