---
name: "rar-kody-w-factory"
description: "Turns any caller-selected group of local RAPP agent.py files into one provisioned, functionally parity-tested Copilot Studio Draft."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/factory", "rar_sha256": "72dc8b72531aa6133effb8dc23175b85889d63f7aa2bece4970ddca60792ddbf", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.3", "author": "kody-w", "tags": ["copilot_studio", "factory", "pipeline", "deployment", "parity"]}
---

# RAPP to Copilot Studio Factory

Turns your Brainstem's AI helpers into one draft in Microsoft Copilot Studio, and tests it.

- **Needs:** a Mac, Copilot Studio and the rest that RAR's copilot_studio_parity_deploy needs; its .py file, in scripts as copilot_studio_deploy_agent.py
- **Sends:** the helpers' code, to GitHub Copilot's model and to your own Copilot Studio
- **Keeps:** each build, in ~/.brainstem/copilot-studio-deployments

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "doctor"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `factory_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "enum": [
        "doctor",
        "plan",
        "build",
        "extend",
        "provision",
        "parity",
        "finalize",
        "verify",
        "release_plan",
        "status"
      ],
      "type": "string"
    },
    "agents": {
      "description": "Tool names, class names, filenames, or paths for the exact local agent.py files to compile.",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "client_id": {
      "description": "Optional public-client ID for published parity.",
      "type": "string"
    },
    "display_name": {
      "description": "Copilot Studio display name.",
      "type": "string"
    },
    "dry_run": {
      "description": "For action=build, generate the complete manifest, snapshots, and brief without initializing or pushing.",
      "type": "boolean"
    },
    "environment": {
      "description": "Target Power Platform environment ID or URL.",
      "type": "string"
    },
    "infrastructure_manifest": {
      "description": "Optional manifest path under run_dir.",
      "type": "string"
    },
    "output_root": {
      "description": "Optional root for a new build.",
      "type": "string"
    },
    "parity_cases": {
      "description": "Optional parity-case path under run_dir.",
      "type": "string"
    },
    "publisher_prefix": {
      "description": "Caller-selected publisher prefix.",
      "type": "string"
    },
    "reuse_parity": {
      "description": "For action=finalize, reuse a live parity run from the last 24 hours after full hash revalidation.",
      "type": "boolean"
    },
    "run_dir": {
      "description": "Existing factory run directory.",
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

RAPP to Copilot Studio Factory — compile selected agent.py files into one Draft.

This is the portable control-plane wrapper for CopilotStudioDeploy. It keeps
the selected local RAPP agents authoritative, preserves an existing Draft when
extending it, and exposes the build -> provision -> parity -> finalize process
as explicit resumable actions.

## In this folder

`factory_agent.py` is `@kody-w/factory` 1.0.3 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
