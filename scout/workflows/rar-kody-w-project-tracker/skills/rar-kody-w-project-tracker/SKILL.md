---
name: "rar-kody-w-project-tracker"
description: "Local-first tracker for a portfolio of AI-agent projects and their MVP statements. Speaks the aibast-agents-library project-tracker web tool's native JSON (projectTrackerData) so data round-trips via its JSON import/export. Add/update projects, set the MVP use case/description/timeline, register agents, and export a file ready to merge-import into the web tool. Data stays on this device \u2014 never in a repo or egg."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@kody-w/project_tracker_agent", "rar_sha256": "0a9452444854c420edbf73b617d392c1a63510890a663455f69d56a4e4ea0fc6", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "kody-w", "tags": ["project", "tracker", "portfolio", "mvp", "local-first", "aibast", "rapplication"]}
---

# Project Tracker

Keeps a list of AI projects for your customers: status, goal, people and notes, on your computer.

- **Keeps:** your projects, in ~/.rapp/project-tracker

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "add_project", "customer_name": "Corner Bakery", "mvp_use_case": "A phone line that says when a cake is ready"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `project_tracker_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "What to do.",
      "enum": [
        "add_project",
        "update_project",
        "set_mvp",
        "attach_agents",
        "add_agent",
        "list_projects",
        "get_project",
        "stats",
        "export_tracker",
        "import_tracker"
      ],
      "type": "string"
    },
    "agent_category": {
      "description": "Custom agent category (add_agent). Default 'other'.",
      "enum": [
        "contract",
        "analysis",
        "workflow",
        "integration",
        "other"
      ],
      "type": "string"
    },
    "agent_description": {
      "description": "Custom agent description (add_agent).",
      "type": "string"
    },
    "agent_name": {
      "description": "Custom agent name (add_agent).",
      "type": "string"
    },
    "agent_status": {
      "description": "Custom agent status (add_agent). Default 'new'.",
      "enum": [
        "existing",
        "new",
        "required"
      ],
      "type": "string"
    },
    "agents": {
      "description": "Agent names to attach to the project (attach_agents / add_project).",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "competing_solution": {
      "description": "Competing solution (e.g. Google/AWS).",
      "type": "string"
    },
    "contract_details": {
      "description": "Contract/commercial details.",
      "type": "string"
    },
    "customer_name": {
      "description": "Customer name. Required for add_project; usable as a lookup key elsewhere.",
      "type": "string"
    },
    "description": {
      "description": "Project description.",
      "type": "string"
    },
    "mvp_description": {
      "description": "The MVP statement (paragraphs).",
      "type": "string"
    },
    "mvp_timeline": {
      "description": "MVP timeline text.",
      "type": "string"
    },
    "mvp_use_case": {
      "description": "One-line MVP use case.",
      "type": "string"
    },
    "notes": {
      "description": "Free-form notes.",
      "type": "string"
    },
    "path": {
      "description": "File path for export_tracker (output) / import_tracker (input).",
      "type": "string"
    },
    "project_id": {
      "description": "Target project id (update/get/set_mvp/attach_agents).",
      "type": "string"
    },
    "stakeholders": {
      "description": "Key stakeholders (free text).",
      "type": "string"
    },
    "status": {
      "description": "Project status. Default 'planning'.",
      "enum": [
        "planning",
        "poc",
        "active",
        "production",
        "completed"
      ],
      "type": "string"
    },
    "type": {
      "description": "Project type. Default 'other'.",
      "enum": [
        "legal",
        "hr",
        "it",
        "compliance",
        "customer-service",
        "other"
      ],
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

project_tracker_agent.py — Local-first project & agent portfolio tracker.

A headless, drop-in RAPP agent that manages a portfolio of AI-agent
opportunities in the EXACT data shape of the aibast-agents-library
"local-first project tracker" web tool:

    microsoft.github.io/aibast-agents-library/tools/localfirst_project_tracker_tool.html

Whatever this agent writes exports and imports straight into that tool's
"Merge Import Data (JSON)" (and vice-versa) because it speaks the tool's native
`projectTrackerData` schema:

    appData = {
      "projects": [ { id, customerName, status, type, description, stakeholders,
                      competingSolution, contractDetails, agents:[names], notes,
                      mvpUseCase, mvpDescription, mvpTimeline,
                      createdDate, updatedDate } ],
      "agents":   { "builtin": [ {name, description, category, status} ],
                    "custom":  [ ... ] },
      "timeline": [ { date, title, description } ]
    }

Local-first: the portfolio lives on THIS device at
    $PROJECT_TRACKER_DIR  or  $RAPP_HOME/project-tracker  or  ~/.rapp/project-tracker
as projectTrackerData.json. It is deliberately kept OUTSIDE any twin workspace,
so packing this twin into an .egg carries the *engine*, never the *portfolio*
(which may hold customer data). Nothing here writes customer data into a repo.

Drop into any brainstem's agents/ dir; the next /chat request exposes a
`ProjectTracker` tool. Stdlib + BasicAgent only — no network, no extra deps.

## In this folder

`project_tracker_agent.py` is `@kody-w/project_tracker_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
