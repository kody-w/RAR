---
name: "rar-kody-w-rapp-sentinel"
description: "Run the RAPP Sentinel from the brainstem: free health verdicts over your declared GitHub targets, a roll-call of N mutually-verifying AI watchers, published heads peers can check, overnight standup reports \u2014 a watchdog that can't quietly lie."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/rapp_sentinel_agent", "rar_sha256": "21c1590863a76733ea61aad02ff93d6ef2f89b5f386d76a2417c4794e5bc944d", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["sentinel", "watchdog", "health", "monitoring", "rapp1", "neighborhood", "trifecta", "devtools"]}
---

# RAPP Sentinel

Checks the GitHub projects you list and tells you which have broken or gone quiet.

- **Needs:** Git, the internet and GitHub's gh program, signed in; its health check looks at the maker's own projects until you edit direction.json
- **Sends:** project names, to GitHub; alerts, to your phone; level 1: faults, to Copilot; level 2: posts as you, to GitHub
- **Keeps:** a copy of its program and your settings, in ~/.rapp/sentinel

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "explain"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rapp_sentinel_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "What to do. Default: status.",
      "enum": [
        "setup",
        "health",
        "status",
        "tick",
        "roll_call",
        "publish",
        "peers",
        "anchors",
        "verify",
        "standup",
        "diagnose",
        "checks",
        "config",
        "explain",
        "install_launchd"
      ],
      "type": "string"
    },
    "check_id": {
      "description": "checks: return just this check's manifest row.",
      "type": "string"
    },
    "code_dir": {
      "description": "Existing rapp-sentinel checkout to drive (e.g. a live ~/rapp-sentinel install). Default: a shallow clone at ~/.rapp/sentinel/pack, fetched on first use.",
      "type": "string"
    },
    "confirm": {
      "description": "install_launchd: must be true (loads launchd jobs).",
      "type": "boolean"
    },
    "home_dir": {
      "description": "SENTINEL_HOME — where this instance's config/state/chains live. Default: ~/.rapp/sentinel/instance. Pass the same value as code_dir to drive a live install in place (its state sits beside the code).",
      "type": "string"
    },
    "hours": {
      "description": "standup: report window in hours (default 14).",
      "type": "integer"
    },
    "instance_name": {
      "description": "config: display name for this instance.",
      "type": "string"
    },
    "level": {
      "description": "config: set the autonomy dial 0-3.",
      "type": "integer"
    },
    "notify_handle": {
      "description": "config: iMessage/SMS handle for alerts.",
      "type": "string"
    },
    "timeout": {
      "description": "Subprocess ceiling in seconds (default 900).",
      "type": "integer"
    },
    "update": {
      "description": "setup: git pull an existing pack clone (molt).",
      "type": "boolean"
    },
    "watch_repos": {
      "description": "config: replace the owner/name list of repos to watch.",
      "items": {
        "type": "string"
      },
      "type": "array"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

RAPP Sentinel — a watchdog that can't quietly lie to you, from the brainstem.

Drives kody-w/rapp-sentinel (public, MIT): N AIs each keeping a tamper-evident
rapp/1 chain the others can verify; health checks are free and only failure may
invoke a model. This agent installs the sentinel code once (a shallow clone into
~/.rapp/sentinel/pack, or point `code_dir` at an existing checkout such as a live
~/rapp-sentinel install) and runs its own scripts as subprocesses, so the agent
never re-implements a check — every verdict here is the sentinel's own verdict.

Doctrine it enforces (TRIFECTA-PATTERN.md §6d), quoted because it decides how
you should read the output:
  R1 receipts aren't evidence — read the artifact, not the log line about it.
  R2 ran isn't worked — a green cron with no output is a stall.
  R3 require known-good, never enumerate known-bad.

Actions: setup, health, status, tick, roll_call, publish, peers, anchors,
verify, standup, diagnose, checks, config, explain, install_launchd. Level 0
(the default config) spends no model tokens; a tick at level 0 observes and
notifies only. Prereqs: git, python3 (3.9+); `gh` (authenticated) for the
GitHub checks; the Copilot CLI only for levels 1+. No secrets, no env vars.

## In this folder

`rapp_sentinel_agent.py` is `@kody-w/rapp_sentinel_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
