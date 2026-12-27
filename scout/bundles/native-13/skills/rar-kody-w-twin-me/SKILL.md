---
name: "rar-kody-w-twin-me"
description: "Pack a GENERIC, PII-stripped digital-twin egg of THIS brainstem so others can hatch your twin on their own machine and use it for anything. Call this whenever the user says 'twin me', 'make a twin egg', 'export my twin', or wants to share their twin. It strips ALL workspace memory, projects, customers, and secrets \u2014 only persona (soul + custom agents + calibration baseline) travels \u2014 and REFUSES if any PII would leak."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/twin_me", "rar_sha256": "821f3c97589ab2bd5ab346d36a2458621f39d568f205b9391893308099efabed", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.3", "author": "Kody Wildfeuer", "tags": ["twin", "egg", "twin-me", "pii-strip", "persona", "portable", "federation", "rapp"]}
---

# TwinMe

Packs your Brainstem's personality and helpers into a file to share, leaving your memories out.

- **Needs:** a Brainstem on this computer, and SOUL_PATH set to its soul.md file; otherwise it finds nothing to pack
- **Keeps:** the file to share, in ~/.rapp/eggs; ones you unpack, in ~/.rapp/twins

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "audit"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `twin_me_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "twin_me/pack = build the egg; audit = scan + report only; hatch = materialize a received egg; status = list local eggs/twins.",
      "enum": [
        "twin_me",
        "pack",
        "audit",
        "hatch",
        "status"
      ],
      "type": "string"
    },
    "display_name": {
      "description": "Optional display name for the twin.",
      "type": "string"
    },
    "dry_run": {
      "description": "Scan and report without writing the egg.",
      "type": "boolean"
    },
    "egg": {
      "description": "For action=hatch: path to a .egg to materialize.",
      "type": "string"
    },
    "flavor": {
      "description": "basic = persona only (soul + memory agents); full = + your custom agents. Default full.",
      "enum": [
        "basic",
        "full"
      ],
      "type": "string"
    },
    "redact": {
      "description": "If true, auto-redact any PII found instead of refusing. Default false.",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

@kody-w/twin_me  —  "twin me"

Pack a GENERIC, PII-stripped digital-twin egg of the current brainstem, hatchable
on anyone else's locally-running brainstem.

Drop this one file into a brainstem's agents/ folder, restart, and the LLM gets a
`TwinMe` tool. Say "twin me" and it emits a portable `.egg` cartridge that carries
ONLY your persona — your soul.md voice, your custom capability agents, the standard
memory pair, and a calibration baseline — with EVERY trace of your workspace data
left behind:

  EXCLUDED wholesale (never enters the egg):
    .brainstem_data/  (the memory corpus — facts, customers, projects)
    conversations/  ·  private/  ·  soul_history/  ·  _versions/
    secrets: .lineage_key · .copilot_token · .copilot_session · .env · voice.zip

  CONTENT-SCANNED (the persona files that DO travel):
    soul.md  ·  rappid.json  ·  agents/*.py

A content PII gate (emails / phones / SSNs / GitHub tokens / secret assignments,
with the canonical allowlist) runs over every file that would travel. If anything
trips, `twin me` REFUSES and tells you exactly where — it never ships a leak
(refusal-is-a-feature, CONSTITUTION Art. XLIV / L). The result is a generic snapshot
of *who you are* that wakes up on another device with NO access to *what you've
worked on*.

The egg is `brainstem-egg/2.1` (repo/ layout) and also declares `scale: twin`, so the
shipped `@kody-w/twin_egg_hatcher` and `@rapp/egg_hatcher` hatch it unchanged into
`~/.rapp/twins/<hash>/`.

CLI:
    python twin_me_agent.py twin-me                  # full generic twin egg of ./ (or $SOUL_PATH dir)
    python twin_me_agent.py twin-me --flavor basic   # persona only (no custom agents)
    python twin_me_agent.py audit                    # scan + report, write nothing
    python twin_me_agent.py hatch --egg twin.egg     # materialize into ~/.rapp/twins/<hash>/

## In this folder

`twin_me_agent.py` is `@kody-w/twin_me` 1.0.3 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
