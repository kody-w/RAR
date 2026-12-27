---
name: "rar-kody-w-kody2day-studio"
description: "Make the daily Kody2day episode: the day's digest \u2192 Claude writes the RAPP lesson, Copilot refutes it, the education-shorts pack renders a narrated 16:9 explainer plus byte-sized Shorts \u2192 queue with YouTube metadata."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/kody2day_studio_agent", "rar_sha256": "d20355f26593583aedbfb7d091a6d6a36b9e1798294baec17cfdc05cfa90b1bb", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Kody Wildfeuer", "tags": ["video", "youtube", "shorts", "education", "kody2day", "hyperframes", "creative", "autonomous"]}
---

# Kody2day Studio

Makes an episode of its maker's YouTube show Kody2day, a video lesson about RAPP plus Shorts.

- **Needs:** git, ffprobe (part of ffmpeg), Node.js, the Claude and Copilot command-line tools signed in, and VibeVoice for a spoken voice
- **Sends:** the show's public notes and script, to Claude and GitHub Copilot, on your accounts
- **Keeps:** its code, logs and videos, in ~/.rapp/kody2day-studio and ~/.rapp/education-shorts

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "queue"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `kody2day_studio_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Default: status.",
      "enum": [
        "run",
        "status",
        "episode",
        "log",
        "queue",
        "episodes",
        "curriculum",
        "setup"
      ],
      "type": "string"
    },
    "code_dir": {
      "description": "A kody2day checkout to use (default ~/.rapp/kody2day-studio/code, cloned on first use).",
      "type": "string"
    },
    "date": {
      "description": "Digest day YYYY-MM-DD (UTC). Default: yesterday for run; latest otherwise.",
      "type": "string"
    },
    "lines": {
      "description": "log: how many tail lines (default 40).",
      "type": "integer"
    },
    "quality": {
      "description": "run: render quality (default high).",
      "enum": [
        "draft",
        "high"
      ],
      "type": "string"
    },
    "shorts": {
      "description": "run: how many byte-sized Shorts (default 3).",
      "type": "integer"
    },
    "skip_render": {
      "description": "run: stop after the scripts pass refute (no MP4).",
      "type": "boolean"
    },
    "tts": {
      "description": "run: narration engine (default vibevoice).",
      "enum": [
        "vibevoice",
        "none"
      ],
      "type": "string"
    }
  },
  "required": [],
  "type": "object"
}
```

## From its maker

Kody2day Studio — make the daily Kody2day episode (long-form + byte-sized Shorts) from the brainstem.

Drives kody-w/kody2day's studio (studio/kody2day_studio.py): the day's public digest →
Claude Code writes the lesson scripts (rapp-education-shorts contracts, pack lints gate them)
→ GitHub Copilot REFUTES (facts must trace to the digest; up to two revision rounds) →
rapp-education-shorts renders a 16:9 narrated explainer + N 9:16 Shorts → every MP4 is
probed → the episode lands in ~/.rapp/kody2day-studio/queue/<date>/ with YOUTUBE.json,
and one rapp/1 frame goes on the live sentinel's `kody2day` chain.

An episode takes 20-40 minutes, so action='run' starts it DETACHED and returns at once;
poll with action='status' / 'log' / 'episode'. The code is cloned on first use into
~/.rapp/kody2day-studio/code (or point code_dir at a checkout). Prereqs on the machine:
git, python3, the claude CLI (signed in), the copilot CLI (signed in), Node/npx for the
HyperFrames renderer, ffprobe; VibeVoice optional (tts='none' renders silent).

## In this folder

`kody2day_studio_agent.py` is `@kody-w/kody2day_studio_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
