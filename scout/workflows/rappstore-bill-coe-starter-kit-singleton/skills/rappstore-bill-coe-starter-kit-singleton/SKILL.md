---
name: "rappstore-bill-coe-starter-kit-singleton"
description: "One-shot onboarding for Bill Whalen's Agent Team (BWAT) neighborhood. Fetches Bill's team's 5 workflow agents over plain HTTPS (no auth), sha256-verifies each against the published manifest, installs them into your local agents/ directory, records the subscription, and returns a friendly Bill-voice orientation. After running, your brainstem has OutcomeFramer / Intake / OutcomeValidator / PM / BillTwin all callable. Use this when a solution engineer in the field wants to be set up for BWAT in one move. Default dry_run=False."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@bill/coe-starter-kit-singleton", "rar_sha256": "50a04db67238b2bedd3817fa3ab4225032fb050531671b5dde126881efac4fbe", "source_kind": "federated-rapplication", "source_commit": null}
---

# coe_starter_kit_agent

Was made to fetch five helpers for planning and checking team work, but their source is gone

- **Needs:** nothing you can install: the GitHub project it fetches from no longer exists, so it can't work for anybody today

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"dry_run": true}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `coe_starter_kit_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "dry_run": {
      "default": false,
      "description": "If true, fetches the manifest + verifies but does NOT write any files. Useful for inspection.",
      "type": "boolean"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

bill_team_starter_agent — the one-file BWAT onboarding agent.

Drop this file into your local brainstem's `agents/` directory. The
brainstem hot-reloads agents on every request, so on your next chat
turn the new agent is callable. Then say something like:

    "set me up for Bill's team"
    "join Bill Whalen's neighborhood"
    "run the bill team starter"

…and this agent will:

  1. Fetch Bill Whalen's Agent Team neighborhood manifest
     (https://github.com/kody-w/billwhalen-agent-team/blob/main/rar/index.json)
  2. Pull each listed agent over plain HTTPS (no auth required).
  3. Verify each against the manifest's sha256 — refuse on mismatch.
  4. Write them into your local agents/ directory, sha256-pinned.
  5. Record the join at ~/.brainstem/neighborhoods.json.
  6. Hand you back a friendly orientation in Bill's voice.

Self-contained. Stdlib only. Works on any RAPP brainstem with
internet access to github.com.

After this agent runs you'll have 5 new agents loaded:
  • BwatOutcomeFramer  — frame the outcome before any build work
  • BwatIntake         — log raw ideas + solutions to local backlog
  • BwatOutcomeValidator — verify delivery before any close
  • BwatPm             — sprint planning + status reports
  • BillTwin           — Bill's digital twin; walks you through the flow

No additional setup. No cloud. Works in a basement at a customer
site with no wifi (after this initial fetch).

## In this folder

`coe_starter_kit_agent.py` is `@bill/coe-starter-kit-singleton` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
