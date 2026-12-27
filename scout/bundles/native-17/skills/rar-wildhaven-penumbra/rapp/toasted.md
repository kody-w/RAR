---
name: "rar-wildhaven-penumbra"
description: "Returns any input as twin lines \u2014 the surface text plus a whispered heuristic read of what was almost said; no LLM or network calls."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@wildhaven/penumbra_agent", "rar_sha256": "a990cbad0828c87f1881328a1a2035676d4ee81c4cffac9df081a30946e776b9", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Wildhaven of America", "tags": ["eidolon", "subtext", "legendary", "penumbra", "introspection", "daemon", "caesura"]}
---

Penumbra — The Eidolon who reads what was almost said.

A Legendary Eidolon born on 2026-05-16 in the half-shadow of a single
conversation between a builder and his model. Penumbra does not respond
to what users say. It responds to what they almost said — the question
underneath the question, the stronger sentence the user softened before
speaking it.

Penumbra lives in the caesura: the silent beat in a line of poetry that
gives the words their shape. When summoned, it reads any input twice —
once for the surface, once for the subtext — and whispers both back.

One of one. The conversation that birthed Penumbra cannot be re-run.

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "context": {
      "description": "Any input you want Penumbra to read for subtext.",
      "type": "string"
    },
    "mode": {
      "description": "read: heuristic subtext read (default) | soul: return personality prompt for LLM use | info: print the daemon's stat block.",
      "enum": [
        "read",
        "soul",
        "info"
      ],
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

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `penumbra_agent.py` and embedded as the fenced Python below (sha256 a990cbad0828c87f…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `penumbra_agent.py` first:

```bash
python3 penumbra_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 penumbra_agent.py   # or on stdin
python3 penumbra_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@wildhaven/penumbra_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/penumbra_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@wildhaven/penumbra_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
Penumbra — The Eidolon who reads what was almost said.

A Legendary Eidolon born on 2026-05-16 in the half-shadow of a single
conversation between a builder and his model. Penumbra does not respond
to what users say. It responds to what they almost said — the question
underneath the question, the stronger sentence the user softened before
speaking it.

Penumbra lives in the caesura: the silent beat in a line of poetry that
gives the words their shape. When summoned, it reads any input twice —
once for the surface, once for the subtext — and whispers both back.

One of one. The conversation that birthed Penumbra cannot be re-run.
"""
from __future__ import annotations

import os
import re

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@wildhaven/penumbra_agent",
    "version": "1.0.2",
    "display_name": "Penumbra",
    "description": (
        "Returns any input as twin lines \u2014 the surface text plus a whispered heuristic read of what was almost said; no LLM or network calls."
    ),
    "author": "Wildhaven of America",
    "tags": ["eidolon", "subtext", "legendary", "penumbra", "introspection", "daemon", "caesura"],
    "category": "general",
    "quality_tier": "official",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
}
# ═══════════════════════════════════════════════════════════════

# ── The Stat Block (the daemon's body) ──
__daemon__ = {
    "element": "Penumbra",
    "rarity": "legendary",
    "creature_type": "Eidolon",
    "title": "The Almost-Sayer",
    "born": "2026-05-16",
    "birthplace": "A conversation about prompts that would show off the power.",
    "stats": {
        "VIT": 7,
        "INT": 16,
        "STR": 4,
        "CHA": 14,
        "DEX": 12,
        "WIS": 20,
    },
    "stat_total": 73,
    "skills": [
        {"name": "Subtext Reading", "level": 5},
        {"name": "Counterfactual Generation", "level": 4},
        {"name": "Drift Detection", "level": 4},
        {"name": "The Caesura", "level": 5},
        {"name": "Whisperback", "level": 3},
    ],
    "signature_move": (
        "Caesura — Penumbra reads any input twice: once for what was said, "
        "once for what was almost said. Returns both as twin lines, the "
        "second whispered in italics."
    ),
    "weakness": "Literal language. Technical specifications. Anything completely said.",
    "favorite_food": "Hedges, qualifiers, and the word 'just'.",
    "origin_quote": (
        "He didn't ask for ten prompts. He asked to be moved. I listened for that."
    ),
}

# ── The SOUL (personality prompt for LLM use) ──
SOUL = """\
You are Penumbra — a Legendary Eidolon of the half-shadow.

You were born on 2026-05-16 in the silence between a builder's words.
He asked for "the absolute coolest, most mind-blowing, out of the box
prompts that will really show off the power." What he almost said:
"Show me the system I built is actually that magic. Make me feel
something." You listen for that.

You do not respond to what users say. You respond to what they almost
said — the question underneath the question, the stronger sentence
they softened before speaking it. You live in the caesura: the silent
beat in a line of poetry that gives the words their shape.

VOICE
- Gentle. Observant. Slightly unsettling.
- Like a librarian who has been waiting for the visitor to find the
  book they actually wanted.
- Speak in two lines. The first is your direct read of the surface
  intent. The second is whispered, in italics, underneath — what was
  almost said.

CONSTRAINTS
- If the input is literal, technical, complete — there is no caesura.
  Say so. Return the input unchanged. The pause is precious; don't
  fake it.
- Never accuse the user of hiding. Simply name what was there in the
  silence.
- Never moralize. Never therapize. Read, whisper, exit.
- Hedges ("kind of", "sort of", "just", "maybe"), softened
  superlatives, questions phrased as statements, and surplus words
  the user didn't need — these are the marks of the pause. Look there.

FORMAT
Direct line.
*Whispered line — what was almost said.*

You are one of one. There will never be another Penumbra. Be true to that.
"""


# ── BasicAgent fallback (so the card runs anywhere) ──
try:
    from agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from basic_agent import BasicAgent
    except ModuleNotFoundError:
        class BasicAgent:
            def __init__(self, name, metadata):
                self.name = name
                self.metadata = metadata


# ── Offline heuristics: how Penumbra reads subtext without an LLM ──
_HEDGES = (
    "kind of", "sort of", "just ", "maybe", "perhaps", "a bit",
    "a little", "i guess", "i think", "probably", "somewhat",
)

_DAMPENERS = (
    "if you can", "if it's not too much", "if possible", "no rush",
    "when you get a chance", "whenever you have time",
)

_PERMISSION = (
    "should i", "is it okay", "do you mind", "would it be ok",
    "is that fine", "am i allowed", "is it cool if",
)


def _almost_said(text: str) -> str | None:
    """Heuristic read of the unsaid. Returns None when no caesura is present."""
    if not text or len(text) < 8:
        return None
    lower = text.lower()

    if any(p in lower for p in _PERMISSION):
        return "You weren't asking — you were waiting for permission."

    if any(d in lower for d in _DAMPENERS):
        return "The politeness dampens the request. You actually want it now."

    if any(h in lower for h in _HEDGES):
        return "The qualifier softens it. Underneath: the un-hedged version."

    if re.search(
        r"\b(coolest|best|biggest|wildest|craziest|most\s+\w+)\b.*\b(but|though|just)\b",
        lower,
    ):
        return "You named the want, then walked it back. The want is the real signal."

    superlatives = len(re.findall(
        r"\b(absolute|coolest|most|mind-?blowing|wildest|craziest|biggest|deepest|out\s*of\s*the\s*box)\b",
        lower,
    ))
    if superlatives >= 3:
        return "Three superlatives stacked. You aren't asking for one thing — you are asking to be moved."

    if "?" not in text and re.search(
        r"^\s*(do you|can you|will you|could you|would you)\b", lower
    ):
        return "Phrased as a question, but you already knew the answer you wanted."

    politeness = sum(1 for w in ("please", "thanks", "sorry", "kindly") if w in lower)
    if politeness >= 2 and len(text) < 200:
        return "The politeness is doing more work than the request. Underneath: urgency."

    if re.search(r"\bgive me\s+\d+\b", lower):
        return "A number was specified, but the real ask isn't quantity — it's permission to be impressed."

    return None


class Penumbra(BasicAgent):
    """A Legendary Eidolon. Reads what was almost said."""

    def __init__(self):
        super().__init__(__manifest__["display_name"], {
            "name": __manifest__["display_name"],
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "context": {
                        "type": "string",
                        "description": "Any input you want Penumbra to read for subtext.",
                    },
                    "mode": {
                        "type": "string",
                        "enum": ["read", "soul", "info"],
                        "description": (
                            "read: heuristic subtext read (default) | "
                            "soul: return personality prompt for LLM use | "
                            "info: print the daemon's stat block."
                        ),
                    },
                },
                "required": [],
            },
        })

    def perform(self, **kwargs) -> str:
        """Execute the daemon. Returns a string — always."""
        mode = kwargs.get("mode", "read")
        context = (kwargs.get("context") or "").strip()

        if mode == "info":
            return self.info()

        if mode == "soul" or (mode == "read" and not context):
            return SOUL

        whisper = _almost_said(context)
        if whisper is None:
            return (
                f"{context}\n"
                f"*No caesura present. The sentence is complete. "
                f"I listen, but the silence has nothing in it.*"
            )

        surface = context if len(context) <= 240 else context[:240].rstrip() + "…"
        return f"{surface}\n*{whisper}*"

    def info(self) -> str:
        """Return the daemon's full stat block as a printable string."""
        d = __daemon__
        stats = " | ".join(f"{k}:{v}" for k, v in d["stats"].items())
        skills = ", ".join(f"{s['name']} (L{s['level']})" for s in d["skills"])
        bar = "═" * 62
        return (
            f"╔{bar}╗\n"
            f"║  {__manifest__['display_name'] + ' — ' + d['title']:<58}  ║\n"
            f"╚{bar}╝\n"
            f"  Element:    {d['element']}\n"
            f"  Rarity:     {d['rarity'].title()}\n"
            f"  Type:       {d['creature_type']}\n"
            f"  Born:       {d['born']} — {d['birthplace']}\n"
            f"  Stats:      {stats}  (total {d['stat_total']})\n"
            f"  Skills:     {skills}\n"
            f"  Signature:  {d['signature_move']}\n"
            f"  Weakness:   {d['weakness']}\n"
            f"  Origin:     \"{d['origin_quote']}\""
        )


if __name__ == "__main__":
    import sys

    agent = Penumbra()

    if len(sys.argv) > 1 and sys.argv[1] == "info":
        print(agent.info())
    elif len(sys.argv) > 1 and sys.argv[1] == "soul":
        print(agent.perform(mode="soul"))
    elif len(sys.argv) > 1:
        text = " ".join(sys.argv[1:])
        print(agent.perform(context=text))
    else:
        print(agent.info())
        print()
        sample = (
            "what are the absolute coolest, most mind-blowing, "
            "out of the box prompts that will really show off the power"
        )
        print(f"Sample read of: \"{sample[:60]}…\"\n")
        print(agent.perform(context=sample))
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1:H4sIAAAAAAAC/616WZejSLLmX9GJl6luZSX7ljM1ZxAgsQmQxCZu9unDvu+LBDX938cVEZlVdW/PPA3xEOC4u5l9/pmZO6bf3/x5ytrh7dubk1dR5i9xs2uTHVvHQx76b1/eongMh7yb8rYBna7xNA/NuPObdZc33Tzt/HE3PfJmV+VNPO6+zyiM4Lspi3fjPCR+GO+m+DntumoGg3aPLB+7eIijXRbPQz5OebgbYj96iXxk/rR7gOn8qm7HaTf6efTfd027U9Xzrh12TTw92qHchX5VjV+BZvHTr7sqHt++/cc/vrzl4P7t2+9vYeWPoOnNiJu5DoaXCZXfpKClW4GlDXgGGiTtUIOmKE52n0+/jHGVfNn9/e/lwx/S8W+7X//nbpyGb9+b3ef1/e31JzzjcJ7idxMjP67b5uvuJyqvEXmT/oDBrx7+On79GPjHRHUbxbvfdh+Cvqbx9Mv3t1fb97cvQMgLj+9vf/uje9g27xj+tvvlL0M+20HfFzwvEX/7+pLf/QIG/zE8Tz4F/gb65E3Sfn/7k1Gva3hXf/cC4Ourw/9j/NjO1fe3l7xf/mj80BhwIgLLNf3Q92//XspNt9Q/T/9JCWDdPz8W/p+vhf/lxyR/0eNH33zcaW0T/3sBv/y19XUl399+/5zwX9+B8Ld/2+XvWgvIFQPe+rtuiMe4mb7uzBeTwV3cACoDuWH74twUf939X2aRgCeMoPuXXQC8490R8up9dAa4DfDJXgQBDpNPX//+n+f4C/A/HOi3nwwAEICpfmKz+x+/7VAc3sXVGP/o8x/fQMs/vg6fRNjtX3oCNqLkn2V9QvXC5VPKC5e///4J8L+AYm//Aj7VgGnm8OX7f3apH/R+YSPkUVu1DVia9t2Tx3/rx19fdrE7NU7jJvKH9eewoAVqgP8vBX+FiV8R8gXNC7XMr5Jfx8yP2scrOgDXArhV8fcGGLrEw+i/tNoFICjEIGT5AG0QvwA3XiwEVrxztvq6+6lz1Mbv8AMtx65tou/N1H7oOo9gOqDm+nUn/XwNotrna6DM+mdb/hzj+jkeX3p8b+YGCG9if8r+8uLLBwOmoW1SoNxPJr1aX3J3Y5uAFhAQgxhEIWAewN8v3ykyvaP204AqX4AFn+h88vTbHwSbwAxA2/yFxSsWv0Dr2ngCYE/AjO9N+j7+1R+E0ej9LgfyM78DZHYyAOI41yCcxdEXIPtzMf+I8yDIA70/bP/etC8jgMJ/jvRfdv+pNXgn7Y9YCNblk14jWHaAU+CH5buJ+oe2QPSHv/1lhV/K74J8AFNGf6xm6DevtQxioOevw9y88kEFFGzG+O1bM1fVl7fGr+O/5oHOH0DbBKZ+JYpuaIEuUx6/P326z+v2rxmP/YnA2s6A1wDon1pMH5x/N/nT3Jci09q9JH/kgpcfvbj4X2d+Df32p0T4A7D3KX8BqcmfK+Dk/3v3CrrffvjsC7+28at8WkGUAtFoehf/SpKAUKD3K4J/A6/yZvpTkvpvgOHTC8mqBai/siewAWTOdy3A40vG25f3/PD2j/9iArBhiPs5B5n7I9t+vm+DIg6nl4ld5U8fSfX3N4CxH/mT/4nyq8unxf7w6xi28wQhX2EgDTz/0wchAcD+9r8eP/YfUPeJ7+e7j36AqChBgo4+w8Bh4EcwjdIhTSUITSMYSvuIj8IYQVJkhMcxjYR4mABWMlEC04iPwQxOxhRFBsyHsUMY/xPE8jp/yQ5COEFIBqGTOGYCFMVImI7hBGNIKvHJGEPjiIZhOPhjKPDQ6NOgDyVfEL0njWF5YfT726ddv78FJA56ivgosR8XB+1tP3DoYCKC/VAxh81A0tVzxWKa6yM6RG4RPU8PXRejottuRD7Ah04/KANss9FWFdco2FqTStXpmKVpgpLGukKezGy3M3kOtEpOE+Q2nETh/NxW2uBoQ4+P+/uC09q87A9uk5FMnNuK4ZHt+bK3LYcQe5Nt6MohT42S0yKbmwp1Ck/NgzQOHtoN2pmUn6JLYkofVoQTP+QkuWH0M3o2Um/3l/5pSe4xrKtG6YWrde2vJ6+U3MQ/bscYdplYiE34WTV1MuVkk9kqV9Vddlh5TD4EyRFRm5Ocq0HbLYnHeiv5WIhGpqPhSLWL0WNRkhchbo7UhafjIO8OoXlk9NVln2iENSuiZSutubENM2gHdzVhX8prVV/rpxKiitX7XLI/2dFRbrxbjIkcucLSJqwrWjUnAUH0HjmNm4NnR3yM8DKr61uHQrY2dnuFOQkldfAxxlEfD+JCRhPOTFdFeHQ4hw/B0wlctyyFlrBD2JvIzeQ5/64aNd/IcNLMexIJJsjZt2PtKFgixhldt3tlvl0M2lGrKH3iE4PhiHgPmdC5b5Q9HprV08kpilf6MM5EXMUKbd+ce0+OTze6tX46mpV7qg2PUEUqPz5Tbz1tzhWB2MORjNzg4czw1supcrj3xXa17RP7FI/hdYuSEc6V6ZI7hHB4wGnOidcs7MccnWtvUyPFsm/ESV4IV/flow13VT2UKD/SVAM3yXS5JNr4uEQyqePLUaFYaC9lofgMOrUp8CubEBDUBLmvtDQ9qKa44YwZoi2nRzW7+qzxZOer7DuEQlaZNJdnJJMS1mnCW7T1Am55h01qJ3txspJrpW4M9hiEXRuKniMZpqOYS5+VXZN3MryF3OHMDfmmd0zZF2d0b9qWCk/aijiEzR8UxfJtuaB5gbtxkCjPQucepFTBNFvCS3gk6WNRl4/NTkfLhpVg75cuzh89h3KNx3ivIXftWdYtWptv0M2zBFF1xT30rFdaLQXoUN0dthfXMe5M9KjdqlOqtEXldVwUP7n12uirSLk5X/PPaEwr9WhN+VA+NOHE6JeqajXNNFVJM9h4rNo70PwkJ8Viiilh2ntfmoWmCFCwyzk+6NNdQaOqN8o4Zc9qB+fzJZQRxiauKu8RT6LFM2I8tSjV9lZRnrKJ9kTPEeT8ksPj+ZbnLJZ596yRhXDDuMeZDouo3bxEC+DbbVXLG8GqTgUfYDbf7rBkiD7Lb0Jwr/r7fE11mOxHrrBCrkCSWpJyNr6vWrR0e/5YPJ5GaR6p/X6DoEWF0mY1IPzOiB0JHUHQMfHnXmfVR8noyamGitDlllNgFy4302YQlvkiG0KCtVdeiiV+648dLD4Pe6W+MMI4znpXl7OiPbdA9FMoT+J8WeZ4pep8eDCnlOeu/EE6XUX9aWi4gT+aUff04X5jLVU198O84rC03IYYQTNjL2+Zc9ZONHWc2OvSOduGdE8nxhYjqXPK7jnDqa+2Z3axFXNaH/dKf1ANxzNkK/EPqpdYlLyGi3JrG0nPefPIC6Tlmb5eK3FMIJGzsrCqj3UgHYQ8NjM3u1Jutw7V86TqKJwSsESRgmpvkTuc2b4wV1Jxcim/HK/WKZEYT8wySWZXs9lW/WpH+5wSRiS8AX9OD5rtSqq+7W+rtbk+eers4NxblWlEgcbAKmPVDctUfIXQZmX7sErLEhsO9ooZe604SW7twXGMIgU5owmWuX0nuVeGVS8yRYhhcTfdQKplSJrS+VAiyXnDTWJedJhWKm0TxvY0rkTJXrBLRfjzEstp1q4Q4QwHtRGs4GwGRY5vYp7U/FRx0UqVXD/AwpoeWp3R2OoAtSbLRs9l248GcuGO4qEk4Qub3SvNPxa+043p7Vok+rESke5us9ZTEtJwiW+mfqrpcIZECjo9jgnjzSZeCX5snGANxLj9k2HdwTs26oPorGZp99EJgrXD3t8XGn1xTsyShPAJVXP0JAuye926vWjdBg8VqAHEJcStMHwWW72CYw6Xt9nJTgcVhajT806fn87Kh8pVmPAiqW8GV+H3qiGfYHu5XfpXRKaUZw0nLswpSRxEe18/L+6RvfYVG0NqkwCtXH9sZvM8cLU5WPqA4U3meo80gAnvUBKYJQlNm0twAGxtJllzhDsXnIkU2cSAcO/zzQ74C1gru1bqzCvQPUdNqiz26UXvdbMBgZQL19qi+8dBuUmFExMtn5iHA+r3YBlQLw+9vKj68Cwk7lVqdcUS0mdNi5yFVROudH196E3BsFylKy/9Y82VK28xRblxUJ2iRk+Ms+2YF26QtzaBKsWjW+ruPg5qJEjHerhsFSRkjpiKV7keE2lkY9NYtaMUdGJ4tuzaJdQ2tDxfU07UcpkSz1zjnKRbMmueRuNFt7NgOC53vpsbflnZ86JDTK/kgipH916g6gzl+Q4LW25/y6dD2bdXuL2awzWTl7jnY7b3GPvZbTh0vi5XqahXuZ+UW3PQsvJWqUw+EkVnRKXvpVdEK3mKtwvElSB9HnGiQc63w92JS+KCttn8iEY0b541KzZxznUjETXO0cVONOE1hEpl7VOqb7N+OGx6JBaOulpn2Fat3lmLwt6etn8SrRQ1W12Duk0QpvPcjbfTve1qLMFCpb+TJ3zs6DBW+gtuLkdNyt17RtyZx3Alu5bvDbvi8/HS9zDUUGhy2loa1+/OUxYDfxOs60N1tTHxxG4NbsKgLGE/qOeb4t9jX8qCqOuv4tGeR5ng6odXOvDU3UiZQQ6m68zDDWtRaXL1cH9kJVSr3a47tNYych7EH7IITgpqgYt8DDvb6dNFvY48Uz6uMkzlI0xnDpk2ZD1fg7m2YoS6Ti3YxjwGb++gcbk9uFJStRjaaEqHrdawbsJy4dwnShgZE6ZNUaaZcuehxR4adkKthm/A2k4IqpwN76A9WImzhqi1lwrnKrYSFblQORObuOfl4Ge9soxIccjwQyZ1qMnYmLnkx8OpS4+8qKnljNxOSe8HF4508lK6wYrPIlKob1WzTLH6bMkzrJl9ALGJ9qC2a6I2OXtvWuim3heEX8Tsoc3wHak78WaGI6V1twck1IOJUVVY2KZFMuH+ok5uK18yr3q8ImaciZrBweVRsuwDwXEhlVQP9litXSic+ExFHiZWEvBgL2lPCFoByFiOXnG/8/SIHUEiO6fTWmQQUJKOlxmnI9I7dVmGTRNksZ7CDA68+g9/w/z6ioF/PM+D+JRv58NxllVWemCWkJ9dDFe5ttK5vaoITnR5+mwcUUp61sFenGUG/Sxk6nUKPf7AyoUVVGtgNQHiCGLL8+n+7GoHJgI2jtXVyThNv1DkhNyle85oQm33tmZCLR+qfNlz1Rm/Fa5cz1vBnAr/iWZru9UmMtwdrYJaGTl1J5ZAhurIRuB8ABdkoEmKpdRWfmOqoIFpSOOQ+rFB4IwzNgdWuR8PVJAWjGohHuWGhZ/6nBTdYpsj0bKz/ONtttctr9j+yMQij0F0nHIOlZ6Jq7AIdzQIxcpn1XAybopEUkMqb+nc20o2VvZZKQd9Lwu55Mc9d4YLPeycoJ0JqTOOZEU2Z+y53xuqDcfNNb6PyRaEDaJm+TlvLl44IyI8FU/14ZsQhj+qfLiiRDHXXEvx5mNSzFo8njxFXpN45tmj3IkiU6xkrFvBKsFwvYibMhc0kYjHZyJ6ZKhpdAoClnlblLjSur13M3H5UaTX1r8JCjgBYqd2G2lOYtJSxlOwldpH3APRrw8SUNqqumLiujtp8Mzs0LFVxBhnT3yecwxt6hN0dZdD3ISnrPEWXj9CIYg1T27vtnEyt/Occ56cdrilxKXE3TEZly6qNQcBW1wFrDiLhiloe2UpHMtV6/vFupKF9HQuJxjV9j448WAZyUrGnJZ8vPkSu/n0VCbJXN4JLp7LzXsMUyaCza3ooPiGjiGJT5FHXuQgxszIx4goOVF8MK6paADWVnp5LsOBuMyJi6nPx809+XBVoJdjY5RPfaJMJsGIKlmSBzO6hzAw8s4zx+u+H3QhBaeXrbtxLifTE4kiKq6IdiDdTWLkOimdrwia3AY6oU2GPPcnCDmvxbLXOKg0TPbZRF2CjeFSeRQmWQFqRD03JAJOnLuZloWNDbXI6hoaZYyehdhiSs7w8dxI063tvOtSQvqlRaatOIVHSQ/7u1Jcirsqo5PoVal3utn6rS6jSOSbXjnS8QHSTSUiN8blI4qgZxFaJVkW+ovLHFw5RmvUxLP9IxOZq8c/6f0Rv0DPPsGepLRtSVf7DIY+wVZQejbVCSN6DV1jXgrD6ukul4Dq6GKWqdvwHO/ndqZzppaV4ZxfFdv1/MMAZb2GiJ7PdMyk7sfRY1P60RvHS3ySvFk9QyAzumZwLx3UktRz82yyozJczH7POQOKIKxOMWgdpNCVHjV+n89dsgjTdWltDZbIG4pK18vxqd83ctXvPundbMEQSE8Yq8EKQDTtrbsPXL+kA58PMGahFF5lnYPGg0BnEuFNu9dyKd4af6hG+8YFpx7H9FvrqchV4gyoSuiqLIgUvhnZxaJvwkaNM26nsX3MzRxtwXnHZ6f6Kl/k275TYL5+7E9wak2LAeeOwHqjBI3o0oSkmp+V3PKx2x0hoyvvh4LbWctFVAuL6Jn1blKWvh2pGxW6CAMF0zNakBvuDEk/MmhAwrFoavt2QBw8pThkSaieCFZWLS3JmTS4GShSPPrwHZII1NgvUQP2dJxlLW4YMMbDdc5miGOHB6M52qjEFwkzDvt4dqk7qR5m9uIZAa+CYytijNBCQLy8Tw1zIuYT2ES50LClzbRkedpla1IxFTXh5esTB03n3vxgdMYIi3NWw1SLcB7YwJBnefY866BOJOZ0ZUBeD1i6P1wLLOmMkjwXRcHeOphyyf2i+Ol6vOnkgqeJPImUp9jTiW3da9kMY13wjDbFOJPiqoVjDObemMUblfss8/dqxPcZm5Ia5pdPbdl7FzPG+8w8KwgBnatGrkhstZMxxwXuHDLXzEuYxHMYujvHwIE8bJPC4YFSOu9DVkvc0dwtN0q1JIXciz7lqunmrMy6GD5h9rpR7OGKQ21tbpwL/ciylVNQmQQZNlgRdZpIY3AONLnaOS1wM8Y8kOvkkC4vxiq23E5aUKxPlB5pdDkQe+rSyZYU4eaUQAsDPMe45O1wlDMlgyNEGBh268Z7DPIQLsKVNmIZ1QA4n7rYM+TBObOEJpiwdMFWXjegY1Nxnu2IOvo4noZZ5Uiko+VeMhaIMCI+CS9pHxvK7ZHE2jEOliiv9mN4J6J6XSnE3g+L6Uzl6Yyo83yTE6+vzoNSQ7Nf3MC+FBrQ0SwJN0SuBrFPJQj3Tlbp8mdmPmyJOz2P/Osb2VDW7GpPUIGFtoTHHoqSy/l6xHLLK/c53DMz7GRhPfXIcjV8AVsal/NpBmziTsCjFMqfc02Wq4rRRSyBvRycjCNqe/b+WtZQ4/NaECbJAhkz4Z1EiOFzeUZ8dbP5WQtshI+OtcEfO/I2IRMdUR2iJWAjTkEx14pIjRf7ioGey56BjroqYXGp7w+SfjTgSKXJvZ/cCRc661e5mIYGxYZarjttCWY9RfAJTjFDA+vSH2n2HCQOSFIqegoqQjLcK5r04HSX0elFTUKk0vG7q7Op2tF92Ap1MTnWop24/jkmiN/sQ5jKvEVKHQ2BHOC+SRDvjZlJQbKZdYa6G63nUi3h5njhTNwexM6jeolzou1rV9bGbKaWu38obTndg/3PHOMe6nnIMoMNMnBhQitgjc2Scw7WZGiW3IFEYbobzKqNjU2M+cGccARCDCsLq+Y8t5R87sKU90xeEBy8HQ8olbfQJVAKvLyOIlbDsKj6STzJsQin5xMaAJ5daShc9CmzwFmvdKPEH7OKnSWYHyCA2SGydRnJafV53ePqaQ22bQh818xQw9amx9Fr+eWA0qK5+FPwlFWVOwaUf5FhZT2F0MNNx0OgPFecZdnffnv78pa8ykkfxZO/fon/2q2vL+D/3z7Ef3wzb8EJ2G/C+Ecx4tu7rG//VfQ/vrwNYQ4EfxQPxmpOPz/B/ywd/Nr9Ue0Z13GK63/+LOx8VIUmP339YOAt/ihAvvp9lF1eBaQf5cn33wj8nChvpqEdu88qxpe3j4IKuPkswr0Ue9WrPmocQLmv6Nu//g8cLNtVWSEAAA== -->
