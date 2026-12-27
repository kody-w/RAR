---
name: "rar-discreetrappers-copilot-studio-transpiler"
description: "Converts RAPP Python agents to fully native Copilot Studio solutions without Function App dependency."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/copilot_studio_transpiler_agent", "rar_sha256": "ee87bb1000f7f33a408097d912f3cd41946d0feb5ce40e7abe37f1938c8acefb", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "author": "Bill Whalen", "tags": ["pipeline", "transpiler", "copilot-studio", "native", "no-code"]}
---

# CopilotStudioTranspiler

Drafts an outline of a Brainstem skill for Microsoft Copilot Studio, without its working code.

- **Needs:** the free Python package pyyaml to write the drafts, and Microsoft Copilot Studio to copy them into by hand; deploying can't work here
- **Keeps:** drafts, in a folder named transpiled, and your deploy settings, beside this skill's folder

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "analyze", "agent_name": "CopilotStudioTranspiler", "agent_file": "copilot_studio_transpiler_agent.py"}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `copilot_studio_transpiler_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "Transpilation action to perform",
      "enum": [
        "transpile",
        "analyze",
        "preview",
        "validate",
        "list_connectors",
        "batch_transpile",
        "package",
        "deploy",
        "deploy_status",
        "configure_deployment"
      ],
      "type": "string"
    },
    "agent_file": {
      "description": "Path to the agent Python file (optional, will search if not provided)",
      "type": "string"
    },
    "agent_list": {
      "description": "List of agent names for batch_transpile",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "agent_name": {
      "description": "Name of the RAPP agent to transpile (e.g., 'FabrikamCaseTriageOrchestrator')",
      "type": "string"
    },
    "client_id": {
      "description": "Azure AD app registration client ID",
      "type": "string"
    },
    "dataverse_alternative": {
      "default": true,
      "description": "Use Dataverse instead of Cosmos DB where possible",
      "type": "boolean"
    },
    "environment_url": {
      "description": "Dataverse environment URL for deployment (e.g., https://org.crm.dynamics.com)",
      "type": "string"
    },
    "include_flows": {
      "default": true,
      "description": "Generate Power Automate flows for complex actions",
      "type": "boolean"
    },
    "output_format": {
      "default": "solution",
      "description": "Output format - 'solution' for importable package",
      "enum": [
        "solution",
        "yaml",
        "json"
      ],
      "type": "string"
    },
    "pattern": {
      "description": "Pattern to match agent names for batch_transpile (e.g., 'contoso')",
      "type": "string"
    },
    "tenant_id": {
      "description": "Azure AD tenant ID for deployment authentication",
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

Copilot Studio Transpiler Agent
Converts RAPP Python agents to fully native Copilot Studio solutions.

This transpiler generates STANDALONE Copilot Studio agents that do NOT require
the RAPP Function App backend. Instead, it maps RAPP capabilities to:
- Native Copilot Studio Topics
- Power Automate Flows (for complex logic)
- Native Connectors (Salesforce, SharePoint, Dataverse, etc.)
- Generative AI capabilities (replaces Azure OpenAI direct calls)

Usage:
    transpiler = CopilotStudioTranspilerAgent()
    result = transpiler.perform(
        action="transpile",
        agent_name="FabrikamCaseTriageOrchestrator",
        output_format="solution"  # or "yaml" for individual files
    )

## In this folder

`copilot_studio_transpiler_agent.py` is `@discreetRappers/copilot_studio_transpiler_agent` 1.0.0 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
