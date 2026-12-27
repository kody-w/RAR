---
name: "rar-kody-w-launch-to-public"
description: "Snapshot a local brainstem's current state and launch it as a public repo (or graft into an existing one) so any cloud AI / brainstem can fetch from raw.githubusercontent.com and resume the work autonomously. Mirrors the ultraplan handoff pattern: local\u2192global launch with a continuation manifest. The inverse of rar_loader/graft (global\u2192local). Default dry_run=True."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/launch_to_public_agent", "rar_sha256": "15f570244d281c16313f2711c180910bd839fce61609a37545358e63b7c1ea24", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.5", "author": "kody-w", "tags": ["launch", "publish", "local-to-global", "bond-technique", "operator-mediated", "platform"]}
---

# Launch to Public

Puts a public copy of your Brainstem, its memory included, on GitHub for another AI to carry on.

- **Needs:** a Brainstem on this computer, because that is what it copies, git, and GitHub's gh tool signed in; the plan works without them
- **Sends:** only with dry_run false: your Brainstem's helpers, words and saved data, to a public GitHub project

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"target_repo": "corner-bakery/cake-line", "neighborhood_name": "Corner Bakery cake line", "instructions": "Finish the phone line that says when a cake is ready. The list of orders works; the voice message is still missing.", "dry_run": true}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `launch_to_public_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "_local_brainstem_dir": {
      "description": "(test-only) treat this dir as both home + src for the snapshot.",
      "type": "string"
    },
    "_local_target_dir": {
      "description": "(test-only) graft into this local dir instead of fork+clone.",
      "type": "string"
    },
    "_skip_push": {
      "description": "(test-only) build locally but skip git push.",
      "type": "boolean"
    },
    "_workspace_dir": {
      "description": "(test-only) persistent workspace for inspection.",
      "type": "string"
    },
    "brainstem_home": {
      "description": "~/.brainstem (default). Where rappid.json + bonds.json live.",
      "type": "string"
    },
    "brainstem_src": {
      "description": "rapp_brainstem src dir (default: ~/.brainstem/src/rapp_brainstem).",
      "type": "string"
    },
    "dry_run": {
      "default": true,
      "type": "boolean"
    },
    "entry_point": {
      "description": "First action the resumer should take (one sentence).",
      "type": "string"
    },
    "instructions": {
      "description": "Markdown text — the continuation instructions any cloud AI will ingest to know what to do next.",
      "type": "string"
    },
    "kernel_version": {
      "default": "0.6.0",
      "type": "string"
    },
    "kind": {
      "default": "neighborhood",
      "type": "string"
    },
    "neighborhood_name": {
      "description": "Display name for the launched neighborhood. Defaults to repo name.",
      "type": "string"
    },
    "target_repo": {
      "description": "<owner>/<repo> destination. New repo created if absent; existing repo gets bond-technique additive graft.",
      "type": "string"
    },
    "verification_steps": {
      "description": "Optional override of the default verification checklist.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "target_repo",
    "instructions"
  ],
  "type": "object"
}
```

## From its maker

launch_to_public_agent — snapshot a local brainstem and launch it as a public repo.

The **inverse direction** of the global→local pattern. So far the stack
has shipped:

    rar_loader  / graft_neighborhood   →  GLOBAL → LOCAL
       (hot-load required agents)         (overlay public onto local repo)

This agent ships the missing direction:

    Launch  →  LOCAL → GLOBAL
       (snapshot the local brainstem's evolving state, plant it as a
        public repo with a continuation manifest, hand off to any cloud
        AI / brainstem to resume autonomously via raw.githubusercontent.com)

Mirrors the **ultraplan handoff pattern**: operator runs a thing
locally, hands the state off (with continuation instructions) to a
cloud session, work continues autonomously, results come back via the
shared substrate (GitHub).

How it works:

    1. Pack the local organism via bond.py::pack_organism — same egg
       schema (brainstem-egg/2.2-organism) used everywhere else.
    2. Compute a launch FINGERPRINT (rappid + sha256 of egg + utc) —
       the content-addressed handoff identity.
    3. Build a `rapp-launch-continuation/1.0` manifest — the markdown
       any cloud AI ingests to know what to do next.
    4. Plant or graft to target_repo (the existing graft agent's bond
       technique guarantees blind-safe additive overlay).
    5. Commit data/launch.egg + LAUNCH_CONTINUATION.md + the
       fingerprint at root.
    6. Optionally enable Pages so the gate is reachable.
    7. Return a handoff envelope including:
         - public gate URL
         - raw URL of the launch egg + continuation manifest
         - resume one-liner
         - sha256 fingerprint for verification

Default `dry_run=True` (safety — never forks/pushes by default).

Schema: `rapp-launch-result/1.0`. Bond event kind: "launch".

## In this folder

`launch_to_public_agent.py` is `@kody-w/launch_to_public_agent` 1.0.5 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
