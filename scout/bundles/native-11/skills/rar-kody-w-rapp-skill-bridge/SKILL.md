---
name: "rar-kody-w-rapp-skill-bridge"
description: "Convert a RAPP agent.py into an installable Claude plugin (SKILL.md + a pinned runner that executes the agent verbatim, so behavior stays deterministic) and convert plugins/skills back into agent.py. Use for: 'turn this agent into a skill', 'make a Claude plugin from this agent', 'import this skill as an agent', 'check if my skill and agent have drifted'."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp_skill_bridge_agent", "rar_sha256": "52bac89841d98a5d1218c0e665e2fdd6dd44ddd6d7d5aa52bbe4cf676141aae4", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["skill", "plugin", "claude-code", "converter", "bridge", "interop", "determinism", "roundtrip"]}
---

# RAPP Skill Bridge

Turns a Brainstem skill into a Claude Code plugin, and turns that plugin back into the original.

- **Needs:** Claude Code, to use the plugins it makes; making them works without
- **Keeps:** the plugin it makes, only in the folder you give as out_dir

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "export", "source": "rapp_skill_bridge_agent.py"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rapp_skill_bridge_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "marketplace": {
      "description": "On export, also emit .claude-plugin/marketplace.json so the bundle's repo is directly installable.",
      "type": "boolean"
    },
    "operation": {
      "description": "export=agent.py to a Claude plugin bundle; import=plugin or SKILL.md back to agent.py (byte-identical when the bundle carries a lock); verify=report drift between a bundle and its carried agent; inspect=identify an artifact.",
      "enum": [
        "export",
        "import",
        "verify",
        "inspect"
      ],
      "type": "string"
    },
    "out_dir": {
      "description": "Directory to write the converted artifact into. Omit for a dry run that returns the full file map without touching disk.",
      "type": "string"
    },
    "publisher": {
      "description": "Publisher namespace for an imported agent, e.g. '@kody-w'. Required by import when the source is a foreign skill.",
      "type": "string"
    },
    "registry_snapshot": {
      "description": "Path to a registry.json used to preflight name, display_name and install-filename collisions before an imported agent is written.",
      "type": "string"
    },
    "source": {
      "description": "Path to the source artifact: an agent .py for export; a plugin directory, a skill directory, or a SKILL.md for import/verify/inspect.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

## From its maker

RAPP Skill Bridge — one artifact, two ecosystems, no drift.

Converts between the two shapes a RAPP capability can take:

  A. ``agent.py``     — a single-file RAPP agent (``__manifest__`` + a
                        ``BasicAgent`` subclass + ``perform()``), the unit
                        the RAR registry publishes and a brainstem loads.
  B. a Claude plugin  — ``.claude-plugin/plugin.json`` + a canonical
                        ``skills/<name>/SKILL.md``, the unit Claude Code
                        (and any skill-aware host) installs.

The determinism problem this solves: a skill is prose that a model
interprets, while an agent is code that executes identically every run.
Converting one into the other by *describing* the behavior would trade
determinism for portability. So the bridge never paraphrases behavior —
the emitted plugin CARRIES the agent verbatim and EXECUTES it through a
pinned runner, and the SKILL.md's only job is to tell the host how to run
it and how to behave when it cannot. Same bytes, same output, either side.

Operations
  export     agent.py  -> plugin bundle (plugin.json, SKILL.md, runner,
             verbatim agent, lock file, optional marketplace entry)
  import     plugin/SKILL.md -> agent.py. Two evidence-selected modes:
             RESTORE (the bundle carries a lock whose digest matches its
             embedded agent -> byte-identical original, zero synthesis) and
             IMPORT (a foreign skill -> a manifest-faithful descriptor
             agent that carries the instructions as DATA; behavior stays a
             human authoring step, by design)
  verify     re-derive digests for an existing pair and report drift
  inspect    genre-detect an artifact (agent / plugin / canonical skill /
             plain markdown) without converting it

Guarantees
  * ``export`` then ``import`` returns the original agent.py byte for byte.
  * Emitted content is a pure function of the source artifact — no
    timestamps, no converter version, no dict-ordering luck. Every render
    runs twice and is refused on any difference (gate G6), so a re-export
    of unchanged input is a true no-op and can never trip the registry's
    version-immutability check.
  * Imported prose never reaches a system prompt: emitted agents are
    forbidden from defining ``system_context()`` (gate G3) and foreign text
    is returned from ``perform()`` in plaintext inside explicit
    untrusted-data markers, so a reviewer reads exactly what ships.
  * Emitted agents import stdlib only (gate G4), which keeps a converted
    artifact away from the brainstem's auto-pip-install path.

Relationship to the estate: ``@kody-w/agent_transpiler_agent`` emits
one-way deployment artifacts for Microsoft surfaces. This agent owns the
different concern of a lossless *round trip* against the skill/plugin
ecosystem, which is why it carries locks, gates, and drift detection.

## In this folder

`rapp_skill_bridge_agent.py` is `@kody-w/rapp_skill_bridge_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
