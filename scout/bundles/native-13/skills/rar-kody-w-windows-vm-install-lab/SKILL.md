---
name: "rar-kody-w-windows-vm-install-lab"
description: "Runs an allowlisted Hyper-V Windows 11 lab for repeatable RAPP installer release testing with an embedded, hash-verified toolkit."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/windows_vm_install_lab_agent", "rar_sha256": "fc726fa63a72e17477e2358af45d9ee652adf5496439df752362372f3b58f9af", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "RAPP Community", "tags": ["windows", "hyper-v", "installer", "testing", "automation"]}
---

# Windows VM Install Lab

Tests the Brainstem installer on practice Windows 11 computers that run inside your own PC.

- **Needs:** a Windows 11 Pro PC with Hyper-V, admin rights, 100 GB free, git, and RAPP's installer project (its folder in RAPP_VM_LAB_REPOSITORY_ROOT)
- **Keeps:** the practice computers and logs, in D:\RappVmLab or your AppData\Local\RappVmLab

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "status"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `windows_vm_install_lab_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Lab operation to start or inspect.",
      "enum": [
        "build_base",
        "cleanup",
        "download_iso",
        "full",
        "setup",
        "status",
        "test"
      ],
      "type": "string"
    },
    "older_than_days": {
      "description": "Retention threshold for cleanup. Default 14.",
      "maximum": 365,
      "minimum": 1,
      "type": "integer"
    },
    "run_id": {
      "description": "Run ID returned by a prior operation. Used by status.",
      "type": "string"
    },
    "scenarios": {
      "description": "Optional scenario subset for test or full.",
      "items": {
        "enum": [
          "fresh",
          "preinstalled",
          "rerun",
          "upgrade"
        ],
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

Control the local Hyper-V release lab for the RAPP Windows installer.

## In this folder

`windows_vm_install_lab_agent.py` is `@kody-w/windows_vm_install_lab_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
