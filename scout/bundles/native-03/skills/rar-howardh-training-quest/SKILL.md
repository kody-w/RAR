---
name: "rar-howardh-training-quest"
description: "Generates a personalized interactive training quest HTML page based on this brainstem's loaded agents and features. Call this when the user wants a training guide, onboarding page, or wants to learn what their brainstem can do. action=generate builds the HTML; action=preview shows an outline."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/training_quest_agent", "rar_sha256": "a583ada09fa44f0d3d88962fea0826ae5877a09dd8639c908e6325c04cc0c36c", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Howard Hoy", "tags": ["training", "onboarding", "quest", "html", "interactive", "gamification"]}
---

# TrainingQuest

Makes a game-like web page that teaches you what the AI helpers in your Brainstem can do.

- **Needs:** a Brainstem on this computer, because it teaches that; put the path of its agents folder in AGENTS_PATH
- **Keeps:** the web page it makes, in a folder deliverables next to this skill's folder

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "preview"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `training_quest_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "generate = build the HTML training quest; preview = show outline only",
      "enum": [
        "generate",
        "preview"
      ],
      "type": "string"
    },
    "title": {
      "description": "Custom title for the training quest (default: 'RAPP Brainstem')",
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

Training Quest Generator — Generates a personalized interactive training quest
HTML based on the brainstem's currently loaded agents and features.

On first contact, this agent scans the loaded agents, reads their metadata
and docstrings, and produces a self-contained HTML training quest tailored
to THIS brainstem's specific capabilities.

The quest always includes core brainstem training (auth, soul, models, memory,
agent management) and adds dynamic checkpoints for each loaded agent.

## Usage Examples

1. "Generate my training quest"
   → TrainingQuest action=generate
   → Builds a personalized HTML quest and opens it

2. "Regenerate my training with a custom title"
   → TrainingQuest action=generate, title="HOLO's Training Academy"

3. "What would my training quest cover?"
   → TrainingQuest action=preview
   → Shows the outline without generating the HTML

## In this folder

`training_quest_agent.py` is `@howardh/training_quest_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
