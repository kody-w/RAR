---
name: "rappstore-rapp-store-novell"
description: "Adversarial pre-review. Twelve skeptic lenses roast your artifact and tell you the evidence that kills each objection. Archetype only \u2014 models no real person, stores no names."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp-store/novell", "rar_sha256": "3c49a6cb033ecdc343190e57d36476840b11af4eb7500eb5638df5f9d5fccf91", "source_kind": "federated-rapplication", "source_commit": null, "tags": ["rapplication", "review", "adversarial", "local-first", "has-ui"]}
---

# novell_agent

Reads your pitch like a hard critic: the tough questions it leaves open, and what would answer each

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "roast", "artifact": "Corner Bakery gets a phone line that says when a cake is ready. It works on my laptop and it is free.", "lenses": ["who_pays", "no_support", "so_what"]}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `novell_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "The action to perform.",
      "enum": [
        "roast",
        "gate",
        "score",
        "lenses",
        "defend",
        "add_lens",
        "export",
        "import_json",
        "policy"
      ],
      "type": "string"
    },
    "artifact": {
      "description": "The text under review (pitch, README, architecture claim, demo script).",
      "type": "string"
    },
    "asks": {
      "description": "add_lens: the real question.",
      "type": "string"
    },
    "barb": {
      "description": "add_lens: the one-liner.",
      "type": "string"
    },
    "blob": {
      "description": "import_json: exported lens JSON.",
      "type": "string"
    },
    "evidence": {
      "description": "defend: the evidence you actually have.",
      "type": "string"
    },
    "id": {
      "description": "add_lens: snake_case id.",
      "type": "string"
    },
    "killed_by": {
      "description": "add_lens: the evidence that closes it.",
      "type": "string"
    },
    "lenses": {
      "description": "Optional subset of lens ids to apply.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "name": {
      "description": "add_lens: display name.",
      "type": "string"
    },
    "objection": {
      "description": "defend: the lens id you are answering.",
      "type": "string"
    },
    "threshold": {
      "description": "gate: max acceptable Novell score (default 25).",
      "type": "integer"
    },
    "voice": {
      "description": "roast: render prose via the host LLM if available (default true). Findings are always returned regardless.",
      "type": "boolean"
    },
    "weight": {
      "description": "add_lens: severity 1-20 (default 5).",
      "type": "integer"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

Novell — the hater you run before the real one shows up.

Novell is an adversarial pre-review rapplication. You hand him an artifact
(a pitch, a README, an architecture claim, a demo script) and he returns the
objections a hostile-but-competent skeptic would raise — ranked, quotable,
and each paired with the specific evidence that kills it.

He is not a person
------------------
Novell is an ARCHETYPE, not a portrait. He is assembled from twelve reusable
*stances* — the objection patterns that recur in every enterprise-AI review,
regardless of who is sitting in the chair. He ingests no transcripts, models
no individual, and stores no names. That is a hard design constraint, not a
disclaimer: `_scrub()` strips person-shaped tokens from every custom lens
before it is ever persisted, so a user cannot accidentally turn their own
copy of Novell into a caricature of a colleague. See `PII_POLICY`.

Named for Novell, Inc. — the company that owned the network and still lost
the shift. The archetype's whole personality is "I have seen this before and
I was right last time." Sometimes he still is. That's the point.

He attacks artifacts, never people
----------------------------------
Every barb in the catalog is aimed at a claim. None is aimed at a human.
The `defend` action exists because the goal is a stronger artifact, not a
funnier insult.

Local-first
-----------
The heuristic path (`gate`, `score`, and the objection ranking inside `roast`)
is pure Python — no network, no key, no LLM. It works on a plane. If the host
brainstem provides `utils.llm.call_llm`, `roast` additionally renders the
objections as prose in Novell's voice; without it you get the structured
findings and the deterministic verdict, which is the part a pipeline needs.

Pipeline use
------------
    novell(action="gate", artifact=open("PITCH.md").read(), threshold=40)

`gate` returns `{"ok": ..., "verdict": "PASS"|"FAIL", "exit_code": 0|1, ...}`
so it drops straight into CI as a pre-review check: fix what Novell finds
before the real reviewer ever sees it.

## In this folder

`novell_agent.py` is `@rapp-store/novell` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
