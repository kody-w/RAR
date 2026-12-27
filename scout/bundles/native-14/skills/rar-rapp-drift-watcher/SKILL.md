---
name: "rar-rapp-drift-watcher"
description: "Watch GitHub drift Issues and stage the fix as a pull request (Fixes #) \u2014 proposes only, never merges or closes. Closes the drift traceability loop: Issue \u2192 PR \u2192 operator merge \u2192 auto-close."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@rapp/drift_watcher", "rar_sha256": "0d87442bbc4330abef6f282af1e095f43c930580b20f1b3ac9ec010fad4187cd", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Kody Wildfeuer", "tags": ["drift", "spec", "github", "issues", "pull-request", "traceability", "steward", "alignment", "operator-mediated"]}
---

# DriftWatcherAgent

Turns RAPP's own GitHub reports of outdated text into proposed fixes for a person to approve.

- **Needs:** GitHub's command-line program gh, signed in; to propose a fix also git, write access, and a report with a fix in it (none is open today)
- **Sends:** only when you confirm: a branch, a pull request and a comment, to that GitHub project

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "list"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `drift_watcher_agent.py`: it is the whole skill.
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
        "list",
        "propose",
        "help"
      ],
      "type": "string"
    },
    "confirm": {
      "description": "propose: False=DRY-RUN plan (default); True=actually stage the PR",
      "type": "boolean"
    },
    "issue": {
      "description": "propose: the drift Issue number to stage a PR for",
      "type": "integer"
    },
    "label": {
      "description": "list: Issue label to watch (default rapp-drift)",
      "type": "string"
    },
    "repo": {
      "description": "propose: target owner/repo to fix (default from the machine block source)",
      "type": "string"
    },
    "tracker": {
      "description": "list: owner/repo holding the drift Issues (default $DRIFT_TRACKER)",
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

DriftWatcherAgent — close the traceability loop on spec drift.

The drift/steward agents FIND drift and (operator-mediated) file GitHub Issues
that carry a machine-readable fix block. This agent is the other half of that
loop: it watches those Issues and STAGES the local-repo fix as a pull request.

It is operator-mediated end to end. It proposes — it never auto-merges and
never auto-closes. The loop stays fully traceable:

    drift detected  →  Issue (rapp-drift-issue/1.0 machine block)
                    →  PR (body says "Fixes #<n>")
                    →  operator reviews + merges
                    →  GitHub auto-closes the Issue via "Fixes #"

So every closed Issue points at exactly the PR that resolved it, and every PR
points back at the Issue that requested it. Nothing closes without a human.

  list                 open drift Issues + their parsed machine blocks
  propose issue=<n>    DRY-RUN the surgical PR (default); confirm=True to stage it
  help

Uses the `gh` CLI via a small subprocess helper. Offline / no-gh → a clean
degraded note. Generic + cover-safe: it never echoes tokens or secrets, and it
refuses path traversal / malformed repo slugs. MIT © Kody Wildfeuer.

## In this folder

`drift_watcher_agent.py` is `@rapp/drift_watcher` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
