---
name: "rar-discreetrappers-rapp-pipeline"
description: "Unified RAPP Pipeline agent for building AI agents from discovery to deployment.\n\nRECOMMENDED: Use 'auto_process' with a project_id - just drop files into Azure storage and the agent handles everything automatically, generating professional PDF reports.\n\nAll actions:\n- AUTO: auto_process (scans inputs, processes, generates reports), generate_report\n- Discovery: prepare_discovery_call, process_transcript, generate_discovery_summary\n- MVP: generate_mvp_poke, prioritize_features, define_scope, estimate_timeline, generate_full_mvp_document\n- Code: generate_agent_code, generate_agent_metadata, generate_agent_tests, generate_deployment_config, review_code\n- Quality Gates: execute_quality_gate (gate: QG1-QG6)\n- Pipeline: get_step_guidance, get_pipeline_status, recommend_next_action, get_step_checklist, validate_step_completion"
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@discreetRappers/rapp_pipeline_agent", "rar_sha256": "a5dc861857f4108578603c1ce6a547ee766c55cd2eb8b0bd5f6cfd1378954089", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.0.2", "author": "Bill Whalen", "tags": ["pipeline", "rapp", "transcript-to-agent", "code-gen", "quality-gates"]}
---

# RAPP

Turns notes from a customer call into a written plan and first code for a new AI helper.

- **Needs:** an Azure OpenAI model (AZURE_OPENAI_ENDPOINT) and sign-in, the packages openai and azure-identity; step lists need none; its PDFs can't work
- **Sends:** the call notes and what you tell it, to your own Azure OpenAI model
- **Keeps:** nothing of use: its files in ~/.rapp/storage hold only a name, so copy the answer itself

## Run it

In this folder, with Python 3:

```bash
python3 scripts/run_agent.py --preflight
python3 scripts/run_agent.py '{"action": "get_pipeline_status", "customer_name": "Corner Bakery", "project_name": "A phone line that says when a cake is ready", "project_data": {"current_step": 3, "completed_steps": [1, 2]}}'
```

The first line says `RAPP_READY`, or `RAPP_DEGRADED` and what is missing here; a part of it may work all the same. The
second is an example that really runs, so first change the JSON to what the person wants.

- What went wrong stands in the answer itself, so read the answer.
- One call may do only a part of the job. If a word on this page isn't clear, look in `rapp_pipeline_agent.py`: it is the whole skill.
- Ask the person before you install anything, and before you send or publish anything.
- If it can't do the job here, say so and do the job your own way. Don't rewrite the agent and call it this skill.
- If you have a tool called `brainstem_chat`, the person's own Brainstem can run it as well.

To keep this skill, put the whole folder where your AI keeps its skills, for example in `~/.claude/skills/`.

## What it takes

```json
{
  "properties": {
    "action": {
      "description": "The RAPP operation to perform. Use 'transcript_to_agent' for fastest transcript-to-deployable-agent workflow. Use 'auto_process' for full pipeline with PDF reports.",
      "enum": [
        "transcript_to_agent",
        "auto_process",
        "generate_report",
        "prepare_discovery_call",
        "process_transcript",
        "generate_discovery_summary",
        "generate_mvp_poke",
        "prioritize_features",
        "define_scope",
        "estimate_timeline",
        "generate_full_mvp_document",
        "generate_agent_code",
        "generate_agent_metadata",
        "generate_agent_tests",
        "generate_deployment_config",
        "review_code",
        "execute_quality_gate",
        "get_step_guidance",
        "get_pipeline_status",
        "recommend_next_action",
        "get_step_checklist",
        "validate_step_completion"
      ],
      "type": "string"
    },
    "agent_description": {
      "description": "Description of agent capabilities",
      "type": "string"
    },
    "agent_name": {
      "description": "Name for generated agent (e.g., 'InventoryOptimizer')",
      "type": "string"
    },
    "agent_priority": {
      "description": "Which agent to prioritize from transcript (e.g., 'contract', 'chargeback', 'social_media')",
      "type": "string"
    },
    "constraints": {
      "description": "Timeline, budget, or technical constraints",
      "type": "object"
    },
    "customer_name": {
      "description": "Customer/company name",
      "type": "string"
    },
    "data_sources": {
      "description": "Data sources for agent integration",
      "items": {
        "type": "object"
      },
      "type": "array"
    },
    "deploy_to_storage": {
      "description": "If true, automatically upload generated agent to Azure File Storage agents/ folder (for transcript_to_agent action)",
      "type": "boolean"
    },
    "discovery_data": {
      "description": "Structured discovery data from transcript processing",
      "type": "object"
    },
    "existing_code": {
      "description": "Existing code for review or test generation",
      "type": "string"
    },
    "features": {
      "description": "List of features/capabilities",
      "items": {
        "type": "string"
      },
      "type": "array"
    },
    "gate": {
      "description": "Quality gate to execute (required for execute_quality_gate action)",
      "enum": [
        "QG1",
        "QG2",
        "QG3",
        "QG4",
        "QG5",
        "QG6"
      ],
      "type": "string"
    },
    "industry": {
      "description": "Customer industry (e.g., retail, healthcare, manufacturing)",
      "type": "string"
    },
    "input_data": {
      "description": "Input data for quality gate validation or other operations",
      "type": "object"
    },
    "problem_statement": {
      "description": "Validated problem statement",
      "type": "string"
    },
    "project_data": {
      "description": "Current project progress data",
      "type": "object"
    },
    "project_id": {
      "description": "Project ID for storing results",
      "type": "string"
    },
    "project_name": {
      "description": "Project name",
      "type": "string"
    },
    "report_type": {
      "description": "Type of report to generate (for generate_report action)",
      "enum": [
        "discovery",
        "qg1",
        "qg2",
        "qg3",
        "qg4",
        "qg5",
        "qg6",
        "mvp",
        "code",
        "deployment",
        "demo",
        "executive_summary",
        "full_pipeline"
      ],
      "type": "string"
    },
    "step": {
      "description": "Pipeline step number (1-14) for guidance/checklist/validation actions",
      "maximum": 14,
      "minimum": 1,
      "type": "integer"
    },
    "transcript": {
      "description": "Discovery call transcript to process",
      "type": "string"
    },
    "user_guid": {
      "description": "User GUID for project data access",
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

RAPP Agent - Unified AI Agent Production Pipeline
Purpose: Single agent for ALL RAPP Pipeline operations from discovery to deployment

This unified agent consolidates all RAPP functionality:
- AUTO-PROCESS: Drop files into Azure storage, agent automatically processes and generates reports
- Discovery: Prepare calls, process transcripts, validate discovery (QG1)
- MVP: Generate proposals, prioritize features, define scope, estimate timeline
- Code: Generate agents, metadata, tests, deployment configs, review code (QG3)
- Quality Gates: Execute QG1-QG6 validations
- Pipeline: Track progress, get guidance, recommend next steps
- REPORTS: Generate professional Microsoft-style PDF reports for any step

AUTOMATED WORKFLOW:
1. Create project folder: rapp_projects/{project_id}/
2. Drop inputs into: rapp_projects/{project_id}/inputs/
   - discovery_transcript.txt - Call transcript
   - customer_feedback.txt - Customer responses
   - code_to_review.py - Code for QG3
   - deployment_metrics.json - Metrics for QG6
3. Call auto_process with project_id
4. Reports generated in: rapp_projects/{project_id}/outputs/

Use this agent for ANY RAPP Pipeline task - it handles all 14 steps.

## In this folder

`rapp_pipeline_agent.py` is `@discreetRappers/rapp_pipeline_agent` 1.0.2 from [RAR](https://kody-w.github.io/RAR/), unchanged. `scripts/run_agent.py`
checks it against the fingerprint in `rapp/agent.lock.json`, then runs it. `rapp/toasted.md` is all of it in one file, for
tools that turn a skill back into an agent; you don't need to read it.
