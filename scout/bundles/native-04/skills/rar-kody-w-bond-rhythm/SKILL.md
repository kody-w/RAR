---
name: "rar-kody-w-bond-rhythm"
description: "Pulse the Bond Rhythm \u2014 the on-going local\u2194global beat for the FULL organism (global body = offspring repos, local body = ~/.brainstem/). Runs the ecosystem audit, classifies any drift as LOCAL\u2192GLOBAL push needed (suggest Launch/Graft) vs GLOBAL\u2192LOCAL pull needed (suggest RarLoader) vs informational, and SUGGESTS concrete next-step actions. Does NOT auto-execute \u2014 operator-mediated by design. Default dry_run=True. Connection-aware: gracefully degrades to local-only when network is unavailable; the next pulse catches the body up."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/bond_rhythm_agent", "rar_sha256": "7bfa5d0afca6919cedff2409abf22fdd8a715525de81426e68025429ef7cb585", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "kody-w", "tags": ["heartbeat", "drift-detection", "ecosystem", "operator-mediated", "bond-pulse", "rhythm"]}
---

# Bond Pulse

Checks which GitHub projects grown from RAPP no longer match it, and suggests the fix for each.

- **Needs:** the RAPP source code from GitHub, its folder given as repo_root; it then checks the maker's projects listed in there, not yours
- **Keeps:** one line for each check, in ~/.brainstem/bonds.json

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"_audit_override": {"mode": "made up", "offspring_count": 3, "drift_count": 2, "offspring": [{"name": "corner-bakery", "kind": "neighborhood", "drift": [{"category": "missing_files"}]}, {"name": "sams-twin", "kind": "twin", "drift": [{"category": "kernel_drift"}]}, {"name": "book-club", "kind": "neighborhood", "ok": true}]}, "_bonds_file": "bonds.json"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `bond_rhythm_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "_audit_override": {
      "description": "(test-only) inject a synthetic audit dict; skip subprocess.",
      "type": "object"
    },
    "_bonds_file": {
      "description": "(test-only) point bonds.json at a sandboxed location.",
      "type": "string"
    },
    "allow_online": {
      "default": false,
      "description": "If true, audit fetches live offspring data; else uses fixtures.",
      "type": "boolean"
    },
    "dry_run": {
      "default": true,
      "description": "Cosmetic — rhythm agent never executes regardless.",
      "type": "boolean"
    },
    "repo_filter": {
      "description": "Restrict pulse to one offspring (name or owner/repo).",
      "type": "string"
    },
    "repo_root": {
      "description": "Override path to RAPP repo root.",
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

bond_rhythm_agent — the Bond Pulse heartbeat.

Per the operator's framing:
    "this is like the digital organism pulsing from its global body to
    the edge parts of its body and back again in a loop to keep them
    aligned when it is possible (connection is available)"
    "you can call this the on-going Bond Pulse: Bond Rhythm — local↔global
    on a beat pulse for the FULL organism (global + local)"

ONE organism, TWO body parts (global = offspring repos, local = the
operator's brainstem at ~/.brainstem/), ONE heartbeat. Each pulse:

    1. Run the audit (tools/ecosystem_audit.py) → see what drifted
    2. Classify each drifted offspring by direction:
         LOCAL→GLOBAL push    (offspring missing what we have locally)
         GLOBAL→LOCAL pull    (offspring has newer state than local)
         INFORMATIONAL        (cosmetic; no action needed)
    3. SUGGEST a concrete next-step action (Launch / Graft / RarLoader)
       — does NOT auto-execute. Operator-mediated by design.
    4. Record kind="rhythm" event in ~/.brainstem/bonds.json
    5. Return rapp-rhythm-pulse/1.0 envelope

Connection-aware: gracefully degrades to local-only when network is
unavailable; sets degraded=True. The next pulse with connection catches
the body up.

Schema: `rapp-rhythm-pulse/1.0`. Bond event kind: `rhythm`.
Default `dry_run=True` (cosmetic — the rhythm agent never executes
anything regardless; the flag is there for API symmetry with the
actuator agents Launch/Graft/RarLoader).

## In this folder

`bond_rhythm_agent.py` is `@kody-w/bond_rhythm_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
