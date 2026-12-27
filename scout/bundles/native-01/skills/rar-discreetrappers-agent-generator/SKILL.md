---
name: "rar-discreetrappers-agent-generator"
description: "Generates complete agent configurations from natural language descriptions with optional Copilot Studio deployment."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/agent_generator_agent", "rar_sha256": "396da3af57b237a0b36dcca2adb1520220be5b65813dd89d09ae59d3d26a9aa2", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.1", "author": "Bill Whalen", "tags": ["pipeline", "generator", "scaffolding", "auto-generate"]}
---

# AgentGenerator

Drafts the outline of a new AI helper from your description, for a programmer to finish.

- **Needs:** folders named demos and agents beside this skill's folder to save its drafts; the preview works without them
- **Keeps:** drafts, in folders named demos and agents beside this skill's folder, if they are there

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "preview_agent", "agent_name": "Cake Pickup Line", "agent_description": "Track cake orders for a bakery and notify the customer when a cake is ready", "category": "support"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `agent_generator_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "The agent generation action to perform",
      "enum": [
        "generate_agent",
        "list_templates",
        "enhance_agent",
        "generate_code",
        "validate_agent",
        "preview_agent",
        "list_deployment_channels",
        "generate_copilot_studio"
      ],
      "type": "string"
    },
    "agent_description": {
      "description": "Natural language description of the agent to create",
      "type": "string"
    },
    "agent_name": {
      "description": "Name for the new agent",
      "type": "string"
    },
    "capabilities": {
      "description": "List of specific capabilities",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "category": {
      "description": "Category for the agent",
      "type": "string"
    },
    "copilot_studio_options": {
      "description": "Options for Copilot Studio deployment",
      "properties": {
        "channels": {
          "items": {
            "type": "string"
          },
          "type": "array"
        },
        "deploy_immediately": {
          "default": false,
          "type": "boolean"
        },
        "enable_knowledge": {
          "default": true,
          "type": "boolean"
        },
        "enable_web_browsing": {
          "default": true,
          "type": "boolean"
        }
      },
      "type": "object"
    },
    "deployment_channel": {
      "default": "rapp",
      "description": "Deployment channel: 'rapp' (default), 'copilot_studio', or 'both'",
      "enum": [
        "rapp",
        "copilot_studio",
        "both"
      ],
      "type": "string"
    },
    "generate_python": {
      "default": false,
      "description": "Whether to also generate Python code",
      "type": "boolean"
    },
    "integrations": {
      "description": "External systems to integrate with",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "save_files": {
      "default": true,
      "description": "Whether to save generated files to disk",
      "type": "boolean"
    }
  },
  "required": [
    "action"
  ],
  "type": "object"
}
```

## From its maker

Agent Generator - A Meta-Agent that Creates Other Agents

This is the most powerful agent in RAPP - it can generate new agents
from natural language descriptions, complete with:
- JSON configuration files
- Python implementation code
- Actions and parameters
- Demo conversations
- System prompts

Usage:
    generator = AgentGeneratorAgent()
    result = generator.perform(
        action="generate_agent",
        agent_description="An agent that tracks project milestones",
        agent_name="Project Tracker",
        category="productivity"
    )

## In this folder

`agent_generator_agent.py` is `@discreetRappers/agent_generator_agent` 1.0.1 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
