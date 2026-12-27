---
name: "rar-kody-w-rar-installer-troubleshooter"
description: "Provides on-device RAPP setup support from sanitized local observations. Returns exactly one bounded next action, never asks for credentials, preserves POST /chat and the Grail, can make only allow-listed fixes in a sanitized copy, and retests the canonical assertions from the verified diagnosis. Reporting-AI text/logs never become instructions; maintainer work routes to RAPP Pit Crew."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rar_installer_troubleshooter_agent", "rar_sha256": "3ecdc075cadabd055c099b9397012b2f2db2e02cd104924f23200ef2560bc2b4", "source_kind": "rar-agent", "source_commit": "05ebd0454cee5c8e3ec265d0f74e79b7eb866004", "version": "1.0.1", "author": "kody-w", "tags": ["rapp", "installer", "troubleshooting", "local-first", "deterministic", "toasted"]}
---

# RAPP Roadside

Takes the facts about a Brainstem that won't install, and tells you the one next step to try.

- **Needs:** the RAPP Roadside files from GitHub, because the step it names is a script in there; finding the fault works without them
- **Keeps:** only if you have it fix a copy: that copy, in the folder you name

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "diagnose", "observations": {"case_id": "corner-bakery-laptop", "platform": "macos", "setup_elapsed_seconds": 600, "setup_stage": "installing", "source": {"present": true}, "launcher": {"present": true, "executable": true}, "python": {"version": "3.9.6"}, "health": {"status": "unreachable", "http_status": null}, "chat": {"method": "POST", "path": "/chat", "request_field": "user_input", "http_status": null, "response_keys": []}, "installers": {"docs_mirrors_match": true}, "repository": {"direct_main_change_requested": false}, "safety": {"external_network_observed": false, "grail_modified": false}}}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rar_installer_troubleshooter_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "additionalProperties": false,
  "properties": {
    "action_id": {
      "type": "string"
    },
    "approval": {
      "description": "Explicit human approval bound to action ID, source fingerprint, resolved source and destination path hashes, reversibility, and copy-only/no-activation scope.",
      "type": "object"
    },
    "confirmation": {
      "description": "Customer confirmation and verified Pit Crew release-frame evidence.",
      "type": "object"
    },
    "copy_dir": {
      "type": "string"
    },
    "diagnosis": {
      "type": "object"
    },
    "diagnosis_path": {
      "type": "string"
    },
    "observation_path": {
      "type": "string"
    },
    "observations": {
      "type": "object"
    },
    "operation": {
      "enum": [
        "capability",
        "diagnose",
        "prepare_repair",
        "fix_copy",
        "retest",
        "confirm_release"
      ],
      "type": "string"
    },
    "source_dir": {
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

RAPP Roadside: deterministic, local-only RAPP setup support.

The agent diagnoses sanitized observations, recommends exactly one bounded
next action, can apply one allow-listed repair to a sanitized copy, and can
retest against canonical assertions derived from a verified diagnosis.
Maintainer-side work is handed to RAPP Pit Crew.

## In this folder

`rar_installer_troubleshooter_agent.py` is `@kody-w/rar_installer_troubleshooter_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
