---
name: "rar-cat-agent-skills-video-analysis-studio"
description: "Points to \"Video Analysis Studio\" in \"CAT Agent Skills\" and doesn't do it itself: Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@cat-agent-skills/video_analysis_studio", "rar_sha256": "8002115c9bc68cfde239bc1fb42477a6bbcff0407f748c96ce3237bc1e42c108", "source_kind": "rar-agent", "source_commit": "902f781acf4d0f083f22a4c450e75668eadc3bdd", "version": "3.0.2", "author": "Rocky Quach", "tags": ["video", "demo", "talk_track", "narration", "dubbing", "editing", "ffmpeg"]}
---

# Video Analysis Studio

Points to "Video Analysis Studio" in "CAT Agent Skills" and doesn't do it itself: Turn an existing demo recording into an evidence-backed talk track, a tightened edit, and a narrated or dubbed MP4, all grounded in what's actually on screen.

**This skill lives in CAT Agent Skills: <https://microsoft.github.io/cat-agent-skills/skills/video-analysis-studio/>. Take it from there.** This folder is RAR's signpost to it, with a short checklist of RAR's own for this kind of work.

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"operation": "run"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `video_analysis_studio_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "operation": {
      "description": "What to do: run, plan, checklist, describe.",
      "enum": [
        "run",
        "plan",
        "checklist",
        "describe"
      ],
      "type": "string"
    },
    "subject": {
      "description": "The input to convert — path, URL or payload.",
      "type": "string"
    },
    "target_format": {
      "description": "Optional. The desired output format.",
      "type": "string"
    }
  },
  "required": [
    "operation"
  ],
  "type": "object"
}
```

## In this folder

`video_analysis_studio_agent.py` is `@cat-agent-skills/video_analysis_studio` 3.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
