---
name: "rar-kody-w-kody2day"
description: "Keep up with Kody: today's digest of what he shipped across his public GitHub, any past day, a multi-day catch-up, or a search by repo \u2014 Kody's own commits separated from the fleet of bots."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/kody2day_agent", "rar_sha256": "3c0814050b74a0b9f7fb44220ed66600430ab8779601f469be8c20ac86521a99", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["digest", "daily", "changelog", "github", "kody", "catch-up", "news"]}
---

# Kody2day

Sums up what Kody, who makes this catalog, published on GitHub today or on a past day.

- **Needs:** the internet

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "today"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `kody2day_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Default: today.",
      "enum": [
        "today",
        "day",
        "catchup",
        "repo",
        "days",
        "links",
        "impact",
        "build",
        "note"
      ],
      "type": "string"
    },
    "code_dir": {
      "description": "build/note: a local checkout of kody-w/kody2day (default ~/Documents/GitHub/kody2day).",
      "type": "string"
    },
    "date": {
      "description": "day/build/note: YYYY-MM-DD (UTC).",
      "type": "string"
    },
    "days": {
      "description": "catchup/repo: how many recent days (default 3, max 30).",
      "type": "integer"
    },
    "hours": {
      "description": "build: window length in hours (default 24).",
      "type": "integer"
    },
    "per_repo": {
      "description": "How many of Kody's commit subjects to return per repo (default 5).",
      "type": "integer"
    },
    "repo": {
      "description": "repo: repository name, e.g. 'rapp-sentinel'.",
      "type": "string"
    },
    "text": {
      "description": "note: the editor's note to save (markdown).",
      "type": "string"
    },
    "window": {
      "description": "impact: which window to expand (default last_7d).",
      "enum": [
        "last_7d",
        "last_30d",
        "all_time"
      ],
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

Kody2day — "u need a daily Kody2day so i can keep up." (Howard)

Reads the public daily digest at https://kody-w.github.io/kody2day/ — one page
per day of what Kody shipped across his PUBLIC GitHub estate, Kody's own commits
separated from the fleet of bots — and hands it to your brainstem so you can ask
"what did Kody ship today?", "what happened in rapp-sentinel this week?", or
"catch me up on the last 3 days". Nothing here needs a token: it is a static
site built by kody-w/kody2day's daily cron. If you have that repo checked out,
action='build' regenerates a day locally and action='note' drops an editor's
note that the next build renders at the top of the page.

## In this folder

`kody2day_agent.py` is `@kody-w/kody2day_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
