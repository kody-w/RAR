---
name: "rar-howardh-prompt-to-video"
description: "Renders videos from structured scene descriptions using Remotion \u2014 title, content, quote, and list scenes with style presets."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/prompt_to_video_agent", "rar_sha256": "ed75b1d6e1bedafee181b2eefc0a1e98a64533df1c7067383cc10450bea4c83f", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.0", "author": "RAPP Contributor", "tags": ["video", "remotion", "render", "mp4", "scenes", "presentation", "prompt_to_video"]}
---

# PromptToVideo

Turns your words into a short silent video of moving text: titles, points, quotes and lists.

- **Needs:** Node.js 18 or newer and the internet; the first video downloads Remotion, a video maker, and a small browser
- **Keeps:** the videos and its workspace, in a .brainstem_data folder beside this skill's folder

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"title": "Cake of the week", "scenes": []}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `prompt_to_video_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "resolution": {
      "description": "Video resolution (default: 1080p)",
      "enum": [
        "1080p",
        "720p",
        "vertical",
        "square"
      ],
      "type": "string"
    },
    "scenes": {
      "description": "Ordered array of scene objects forming the video",
      "items": {
        "properties": {
          "accent_color": {
            "description": "Hex accent color",
            "type": "string"
          },
          "background_color": {
            "description": "Hex background color",
            "type": "string"
          },
          "duration_seconds": {
            "description": "Duration in seconds (default: 4 for title, 6 for others)",
            "type": "number"
          },
          "items": {
            "description": "Bullet items (for list scenes)",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "subtitle": {
            "description": "Secondary text (subtitle/body/attribution)",
            "type": "string"
          },
          "text": {
            "description": "Primary text (title/heading/quote)",
            "type": "string"
          },
          "text_color": {
            "description": "Hex text color",
            "type": "string"
          },
          "type": {
            "description": "Scene layout type",
            "enum": [
              "title",
              "content",
              "quote",
              "list"
            ],
            "type": "string"
          }
        },
        "required": [
          "type",
          "text"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "style": {
      "description": "Visual style preset (default: bold)",
      "enum": [
        "minimal",
        "bold",
        "neon",
        "warm"
      ],
      "type": "string"
    },
    "title": {
      "description": "Video title (used for filename and title scene)",
      "type": "string"
    }
  },
  "required": [
    "title",
    "scenes"
  ],
  "type": "object"
}
```

## From its maker

PromptToVideo Agent — Renders videos from structured scene descriptions using Remotion.

Assimilated from:
- remotion-dev/remotion (React video framework — programmatic rendering)
- remotion-dev/template-prompt-to-video (story-to-video pipeline & timeline model)
- jhartquist/claude-remotion-kickstart (component patterns & composition factory)

The LLM breaks a user's prompt into scenes; this agent writes them into a
Remotion workspace and renders to MP4.  First run creates the workspace and
installs dependencies (~30s).  Subsequent renders reuse the workspace.

Scene types: title, content, quote, list
Style presets: bold (dark+red), minimal (light+blue), neon (dark+green), warm (dark+orange)

## In this folder

`prompt_to_video_agent.py` is `@howardh/prompt_to_video_agent` 1.1.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
