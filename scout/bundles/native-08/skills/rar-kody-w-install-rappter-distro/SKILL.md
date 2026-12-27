---
name: "rar-kody-w-install-rappter-distro"
description: "Installs the full rappter-distro over a bare kernel by fetching files from raw.githubusercontent.com with per-file sha256 verification."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/install_rappter_distro_agent", "rar_sha256": "4726c64035f3349a2a3798133b590789585ee1265c304e405b06f58251defefa", "source_kind": "rar-agent", "source_commit": "83d02905abcb28884e4e244829dbb172a4f83df7", "version": "1.0.3", "author": "Kody Wildfeuer", "tags": ["installer", "distro", "rappter", "bootstrap", "organism"]}
---

# Install Rappter Distro

Sets up a second, fuller Brainstem called Rappter in its own folder, beside the one you have.

- **Needs:** a Brainstem on this computer, because it copies that one, and the internet; today it refuses 7 of its 50 files and ends with an error
- **Keeps:** a second Brainstem, in ~/.brainstem-rappter

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "check"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `install_rappter_distro_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "'check'   = source kernel discovered? where will target land? (read-only). 'status'  = state at source_home and target_home. 'dry-run' = walk both phases, write nothing. 'hatch'   = copy kernel + lay distro. Requires confirm=true.",
      "enum": [
        "check",
        "status",
        "dry-run",
        "hatch"
      ],
      "type": "string"
    },
    "branch": {
      "default": "main",
      "description": "Git branch of kody-w/rappter-distro to install from. Defaults to 'main'.",
      "type": "string"
    },
    "confirm": {
      "default": false,
      "description": "Required true for action='hatch'. Without it, hatch refuses and returns a dry-run preview instead.",
      "type": "boolean"
    },
    "source_home": {
      "description": "Path to the canonical grail brainstem install. Defaults to $BRAINSTEM_HOME or ~/.brainstem. Read-only — never modified.",
      "type": "string"
    },
    "target_home": {
      "description": "Where to hatch the rappter organism. Defaults to $RAPPTER_HOME or ~/.brainstem-rappter. Created if missing; kernel + distro files land here.",
      "type": "string"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

install_distro_agent.py — single-file installer for the rappter-distro.

Drop this one file into ~/.brainstem/agents/ on any grail-kernel install and
the brainstem will hot-load it on the next request. Once loaded, the LLM
(or a direct tool-call) can invoke it to pull the full rappter-distro down
over the bare kernel — organs, senses, lib/, the rich UI, the @rappter
agents — without needing a separate curl|bash step.

The agent fetches the distro file-by-file from raw.githubusercontent.com,
driven by MANIFEST.json checked into the repo root. The fetch protocol is
two phases:

    1. GET https://raw.githubusercontent.com/kody-w/rappter-distro/<branch>/MANIFEST.json
    2. for each entry in manifest["files"]:
           GET https://raw.githubusercontent.com/kody-w/rappter-distro/<branch>/<entry["src"]>
           verify sha256, write to <brainstem_home>/<entry["dst"]>

This mirrors the "rebuild estate from pure GitHub raw data" pattern
(tools/rebuild_estate.py): the install state is provably a function of
the canonical raw URLs, with no zipball/clone hop in the middle.

Same single-file is also the manifest generator. Run it from a local
checkout with `--build-manifest` and it walks LAYOUT, computes sha256
for each file, and writes MANIFEST.json. The agent does the inverse
walk at install time.

Kernel-untouched contract: never writes to brainstem.py, VERSION, or
basic_agent.py. The drift-check one-liner in MIGRATION_NOTES.md should
still pass after running this agent.

Actions:
    check    — read-only: confirms a kernel is present, reports versions.
    status   — reports what's currently installed locally.
    dry-run  — fetches the manifest + every file, verifies hashes, but
               writes nothing; returns the exact install plan.
    install  — applies the manifest. Requires confirm=True.

Stdlib only — urllib, json, hashlib, os, sys.

## In this folder

`install_rappter_distro_agent.py` is `@kody-w/install_rappter_distro_agent` 1.0.3 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
